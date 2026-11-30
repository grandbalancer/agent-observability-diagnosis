import json
import math
import os
import socket
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from pathlib import Path

from .common import PROMPTS, SCHEMA, SEED, STEPS, json_bytes, sha256
from .runtime import ToolError


class RejectRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class HypothesisModel:
    max_input_bytes = 12000
    max_output_tokens = 192

    def __init__(self, config):
        endpoint = urlsplit(config["endpoint"])
        if endpoint.scheme != "https" or not endpoint.hostname or endpoint.username or endpoint.password:
            raise ValueError("endpoint должен быть HTTPS URL")
        self.config = config
        self.api_key = os.environ.get(config.get("key_env", "DIAGNOSIS_API_KEY"))
        if not self.api_key:
            raise ValueError("Задайте переменную окружения для ключа API")
        self.version = config["model_version"]
        if not self.version or self.version.casefold().endswith((":latest", "-latest", "/latest")):
            raise ValueError("Задайте закреплённую версию модели")
        self.input_price = float(config["input_usd_per_million"])
        self.output_price = float(config["output_usd_per_million"])
        if any(not math.isfinite(price) or price < 0 for price in (self.input_price, self.output_price)):
            raise ValueError("Тарифы должны быть конечными неотрицательными числами")
        self.reserve = self.price(self.max_input_bytes, self.max_output_tokens)
        self.opener = build_opener(RejectRedirects())

    def price(self, input_tokens, output_tokens):
        return (input_tokens * self.input_price + output_tokens * self.output_price) / 1_000_000

    def _complete(self, messages, timeout):
        body = {"model": self.version, "messages": messages, "temperature": 0,
                "max_tokens": self.max_output_tokens}
        if self.config.get("supports_seed", False):
            body["seed"] = SEED
        request = Request(self.config["endpoint"], data=json_bytes(body),
                          headers={"Authorization": "Bearer " + self.api_key, "Content-Type": "application/json"})
        try:
            with self.opener.open(request, timeout=timeout) as response:
                data = json.loads(response.read(65537))
        except HTTPError as exc:
            raise ToolError("unavailable" if exc.code in (408, 429) or exc.code >= 500 else "invalid_arguments") from None
        except (TimeoutError, socket.timeout):
            raise ToolError("timeout") from None
        except (URLError, OSError):
            raise ToolError("unavailable") from None
        except (ValueError, UnicodeError):
            raise ToolError("invalid_response") from None
        try:
            if data["model"] != self.config.get("response_model", self.version):
                raise ValueError("unexpected model revision")
            usage = data["usage"]
            n_in, n_out = usage["prompt_tokens"], usage["completion_tokens"]
            if type(n_in) is not int or type(n_out) is not int or min(n_in, n_out) < 0:
                raise ValueError("invalid token counts")
        except (ValueError, KeyError, TypeError):
            raise ToolError("invalid_response") from None
        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, TypeError, IndexError):
            content = None
        return content, n_in, n_out

    def _usage(self, n_in, n_out, **extra):
        return {"input_tokens": n_in, "output_tokens": n_out, "cost_usd": self.price(n_in, n_out),
                "cost_kind": "tariff_times_usage", **extra}

    def choose(self, candidates, complaint, *, timeout):
        # Передаём коды наблюдений, а не сырые документы, пути и содержимое трейса.
        payload = {"candidates": candidates}
        if self.config.get("include_complaint", False):
            payload["complaint"] = complaint[:1000]
        messages = [{"role": "system", "content": PROMPTS["diagnose"]["text"]},
                    {"role": "user", "content": json_bytes(payload).decode("utf-8")}]
        if len(json_bytes(messages)) + 256 > self.max_input_bytes:
            messages[1]["content"] = json_bytes({"candidates": candidates}).decode("utf-8")
        complaint_included = "complaint" in json.loads(messages[1]["content"])
        content, n_in, n_out = self._complete(messages, timeout)
        valid_steps = {item["step"] for item in candidates}
        try:
            proposal = json.loads(content)
            if not isinstance(proposal, dict) or set(proposal) != {"steps"}:
                raise ValueError("unexpected proposal fields")
            steps = proposal["steps"]
            if (not isinstance(steps, list) or len(steps) > 3
                    or any(not isinstance(step, str) or step not in valid_steps or step not in STEPS for step in steps)):
                raise ValueError("unknown step")
            steps = list(dict.fromkeys(steps))
            error = None
        except (ValueError, KeyError, TypeError, IndexError):
            steps, error = [], "invalid_response"
        return {"steps": steps, "error": error,
                "usage": self._usage(n_in, n_out, complaint_included=complaint_included)}

    def propose_reference(self, context, complaint, *, timeout):
        """Модель предлагает эталон итога. Проверку по источнику и статус выполняет код."""
        payload = {"query": context["query"], "context": context.get("context", [])[-4:],
                   "parse": context["parse"], "final": context["final"]}
        if self.config.get("include_complaint", False):
            payload["complaint"] = complaint[:1000]
        catalog = context.get("catalog") or []
        if self.config.get("include_source_catalog", False):
            payload["catalog"] = {"columns": ["doc_id", "filename", "format", "source_type", "uploaded_at"],
                                  "rows": catalog}
        messages = [{"role": "system", "content": PROMPTS["reference"]["text"]},
                    {"role": "user", "content": json_bytes(payload).decode("utf-8")}]
        while len(json_bytes(messages)) + 256 > self.max_input_bytes and payload.get("catalog", {}).get("rows"):
            payload["catalog"]["rows"] = payload["catalog"]["rows"][:-10]
            payload["catalog_truncated"] = True
            messages[1]["content"] = json_bytes(payload).decode("utf-8")
        if len(json_bytes(messages)) + 256 > self.max_input_bytes:
            return {"reference": None, "error": "input_too_large",
                    "usage": self._usage(0, 0, complaint_included=False, catalog_rows=0)}
        sent = json.loads(messages[1]["content"])
        known = {row[0] for row in sent.get("catalog", {}).get("rows", [])}
        content, n_in, n_out = self._complete(messages, timeout)
        try:
            reference = parse_reference(content, known)
            error = None
        except (ValueError, KeyError, TypeError):
            reference, error = None, "invalid_response"
        return {"reference": reference, "error": error,
                "usage": self._usage(n_in, n_out, complaint_included="complaint" in sent,
                                     catalog_rows=len(known))}


ACTIONS = {"search", "no_result", "refuse", "clarify"}


def parse_reference(content, known_doc_ids):
    """Строгая схема ответа: лишние поля, чужие ID и неизвестные фильтры отклоняются."""
    proposal = json.loads(content)
    if not isinstance(proposal, dict) or not set(proposal) <= {"action", "doc_ids", "filters"}:
        raise ValueError("unexpected reference fields")
    action = proposal.get("action")
    if action is not None and action not in ACTIONS:
        raise ValueError("unknown action")
    doc_ids = proposal.get("doc_ids") or []
    if (not isinstance(doc_ids, list) or len(doc_ids) > 5
            or any(not isinstance(d, str) or d not in known_doc_ids for d in doc_ids)):
        raise ValueError("unknown document")
    filters = proposal.get("filters") or {}
    if not isinstance(filters, dict) or any(key not in SCHEMA for key in filters):
        raise ValueError("unknown filter")
    for value in filters.values():
        if isinstance(value, dict):
            if not value or not set(value) <= {"gte", "lt", "event"} or any(not isinstance(v, str) for v in value.values()):
                raise ValueError("invalid range")
        elif not isinstance(value, str):
            raise ValueError("invalid filter value")
    return {"action": action, "doc_ids": list(dict.fromkeys(doc_ids)), "filters": filters}


class RecordedModel(HypothesisModel):
    """Модель на записанных ответах: без сети и без оплаты.

    Ключ ответа — SHA-256 сериализованных сообщений. Если ответа нет, запрос дописывается в файл
    запросов, а вызов завершается кодом unavailable. Так один прогон собирает запросы, а следующий
    воспроизводит ответы, записанные моделью в изолированном контексте.
    """

    def __init__(self, config, base=Path.cwd()):
        self.config = config
        self.version = config["model_version"]
        self.input_price = self.output_price = 0.0
        self.reserve = 0.0
        self.responses_path = base / config["responses"]
        self.requests_path = base / config.get("requests", config["responses"].replace("responses", "requests"))
        self.responses = {}
        if self.responses_path.exists():
            for line in self.responses_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    row = json.loads(line)
                    self.responses[row["request_sha256"]] = row
        self.recorded = set()

    def _complete(self, messages, timeout):
        key = sha256(json_bytes(messages))
        n_in = math.ceil(len(json_bytes(messages)) / 4)
        row = self.responses.get(key)
        if row is not None and self.config.get("log_used") and key not in self.recorded:
            self.recorded.add(key)
            with (Path.cwd() / self.config["log_used"]).open("a", encoding="utf-8", newline="\n") as file:
                file.write(json.dumps({"request_sha256": key, "messages": messages}, ensure_ascii=False) + "\n")
        if row is None:
            if key not in self.recorded:
                self.recorded.add(key)
                self.requests_path.parent.mkdir(parents=True, exist_ok=True)
                with self.requests_path.open("a", encoding="utf-8", newline="\n") as file:
                    file.write(json.dumps({"request_sha256": key, "messages": messages}, ensure_ascii=False) + "\n")
            raise ToolError("unavailable")
        return row["content"], n_in, math.ceil(len(row["content"].encode("utf-8")) / 4)

    def _usage(self, n_in, n_out, **extra):
        return {"input_tokens": n_in, "output_tokens": n_out, "cost_usd": 0.0,
                "cost_kind": "recorded_response_estimated_tokens", **extra}
