import json
import math
import os
import socket
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from pathlib import Path

from .adapters.junkie_schema import SCHEMA
from .common import PROMPTS, SEED, json_bytes, sha256
from .runtime import ToolError


class RejectRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class HypothesisModel:
    max_input_bytes = 12000

    def __init__(self, config):
        endpoint = urlsplit(config["endpoint"])
        local_http = endpoint.scheme == "http" and endpoint.hostname in {"127.0.0.1", "::1"}
        if (not endpoint.hostname or endpoint.username is not None or endpoint.password is not None
                or (endpoint.scheme != "https" and not local_http)):
            raise ValueError("HTTP разрешён только для локального прокси на 127.0.0.1 или ::1")
        self.config = config
        self.version = config["model_version"]
        self.api_key = os.environ[config.get("key_env", "DIAGNOSIS_API_KEY")]
        max_tokens = config.get("max_output_tokens", 384)
        self.parameters = {"model": self.version, "max_tokens": max_tokens, "stream": False}
        for name in ("reasoning_effort", "temperature"):
            if config.get(name) is not None:
                self.parameters[name] = config[name]
        if config.get("supports_seed"):
            self.parameters["seed"] = SEED
        self.input_price = float(config["input_usd_per_million"])
        self.output_price = float(config["output_usd_per_million"])
        if any(not math.isfinite(price) or price < 0 for price in (self.input_price, self.output_price)):
            raise ValueError("Тарифы должны быть конечными неотрицательными числами")
        self.reserve = self.price(self.max_input_bytes, max_tokens)
        self.opener = (build_opener(ProxyHandler({}), RejectRedirects()) if local_http
                       else build_opener(RejectRedirects()))

    def price(self, input_tokens, output_tokens):
        return (input_tokens * self.input_price + output_tokens * self.output_price) / 1_000_000

    def _complete(self, messages, timeout):
        body = {"messages": messages, **self.parameters}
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
            response_model = data["model"]
            usage = data["usage"]
            n_in, n_out = usage["prompt_tokens"], usage["completion_tokens"]
        except (KeyError, TypeError):
            raise ToolError("invalid_response") from None
        if (response_model != self.config.get("response_model", self.version)
                or type(n_in) is not int or type(n_out) is not int or min(n_in, n_out) < 0):
            raise ToolError("invalid_response")
        try:
            choice = data["choices"][0]
            content = choice["message"]["content"]
            finish = choice.get("finish_reason")
        except (KeyError, TypeError, IndexError):
            content, finish = None, None
        usage = self._usage(n_in, n_out, finish_reason=finish, response_model=response_model,
                            reasoning_tokens=(usage.get("completion_tokens_details") or {}).get("reasoning_tokens"))
        return content, usage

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
        content, usage = self._complete(messages, timeout)
        valid_steps = {item["step"] for item in candidates}
        try:
            proposal = json.loads(content)
        except (ValueError, TypeError):
            proposal = None
        steps = proposal.get("steps") if isinstance(proposal, dict) and set(proposal) == {"steps"} else None
        if (isinstance(steps, list) and len(steps) <= 3
                and all(isinstance(step, str) and step in valid_steps for step in steps)):
            steps, error = list(dict.fromkeys(steps)), None
        else:
            steps, error = [], "invalid_response"
        return {"steps": steps, "error": error,
                "usage": dict(usage, complaint_included=complaint_included)}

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
        content, usage = self._complete(messages, timeout)
        try:
            reference = parse_reference(content, known)
            error = None
        except (ValueError, KeyError, TypeError):
            reference, error = None, "invalid_response"
        return {"reference": reference, "error": error,
                "usage": dict(usage, complaint_included="complaint" in sent, catalog_rows=len(known))}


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
    for key, value in filters.items():
        if key in {"content_date", "uploaded_at"}:
            allowed = {"gte", "lt", "event"} if key == "content_date" else {"gte", "lt"}
            if (not isinstance(value, dict) or not value or not set(value) <= allowed
                    or any(not isinstance(v, str) for v in value.values())):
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
        return row["content"], self._usage(n_in, math.ceil(len(row["content"].encode("utf-8")) / 4))

    def _usage(self, n_in, n_out, **extra):
        return {"input_tokens": n_in, "output_tokens": n_out, "cost_usd": 0.0,
                "cost_kind": "recorded_response_estimated_tokens", **extra}
