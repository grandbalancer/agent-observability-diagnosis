import math
import os
from copy import copy
from pathlib import Path
from urllib.parse import urlsplit

import httpx
import openai
import tiktoken
from pydantic import BaseModel, Field

from .common import PROMPTS, SEED, json_bytes, jsonl, sha256
from .runtime import ToolError


class Steps(BaseModel, extra="forbid"):
    steps: list[str] = Field(max_length=3)


def response_format(schema):
    return {"type": "json_schema", "json_schema": {
        "name": schema.__name__, "schema": schema.model_json_schema(), "strict": True}}


def append_row(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("ab") as stream:
        stream.write(json_bytes(row) + b"\n")


class HypothesisModel:
    def __init__(self, config, responses_path=None):
        self.config = config
        self.version = config.get("model_version", "")
        if not self.version.strip() or self.version.lower().endswith("latest"):
            raise ValueError("Закрепите версию в model_version")
        self.responses_path = responses_path
        self.analysis_id = None
        self.call_number = 0
        self.encoding = tiktoken.get_encoding("o200k_base")
        self.max_input_tokens = config.get("max_input_tokens", 4096)
        max_tokens = config.get("max_output_tokens", 384)
        self.parameters = {"model": self.version, "max_tokens": max_tokens, "stream": False}
        for name in ("reasoning_effort", "temperature"):
            if config.get(name) is not None:
                self.parameters[name] = config[name]
        if config.get("supports_seed"):
            self.parameters["seed"] = SEED
        self.input_price = float(config.get("input_usd_per_million", 0))
        self.output_price = float(config.get("output_usd_per_million", 0))
        if any(not math.isfinite(price) or price < 0 for price in (self.input_price, self.output_price)):
            raise ValueError("Тарифы должны быть конечными неотрицательными числами")
        self.reserve = self.price(self.max_input_tokens, max_tokens)
        if config.get("kind") == "recorded":
            return
        key = config.get("key_env", "DIAGNOSIS_API_KEY")
        if not os.getenv(key):
            raise ValueError(f"Укажите клиентский ключ в {key}")
        endpoint = urlsplit(config["endpoint"])
        local = endpoint.hostname in {"127.0.0.1", "::1"}
        if (not endpoint.hostname or endpoint.username is not None or endpoint.password is not None
                or not (endpoint.scheme == "https" or local and endpoint.scheme == "http")):
            raise ValueError("HTTP разрешён только для локального прокси на 127.0.0.1 или ::1")
        self.client = openai.OpenAI(
            api_key=os.environ[key], max_retries=0,
            base_url=config["endpoint"].removesuffix("/chat/completions"),
            http_client=httpx.Client(trust_env=not local, follow_redirects=False))

    def for_analysis(self, analysis_id):
        model = copy(self)
        model.analysis_id = analysis_id
        model.call_number = 0
        return model

    def price(self, input_tokens, output_tokens):
        return (input_tokens * self.input_price + output_tokens * self.output_price) / 1_000_000

    def _complete(self, request, timeout):
        try:
            answer = self.client.chat.completions.create(**request, timeout=timeout)
        except openai.APITimeoutError:
            raise ToolError("timeout") from None
        except openai.APIStatusError as exc:
            retry = exc.response.headers.get("retry-after", "")
            if exc.status_code == 429 or (exc.status_code == 503 and retry):
                error = ToolError("rate_limit")
                error.retry_after = int(retry) if retry.isdecimal() else 60
                raise error from None
            temporary = exc.status_code == 408 or exc.status_code >= 500
            raise ToolError("unavailable" if temporary else "invalid_arguments") from None
        except openai.APIError:
            raise ToolError("unavailable") from None
        try:
            choice = answer.choices[0]
            usage = answer.usage
            n_in, n_out = usage.prompt_tokens, usage.completion_tokens
            if (answer.model != self.config.get("response_model", self.version)
                    or type(n_in) is not int or type(n_out) is not int or min(n_in, n_out) < 0):
                raise ToolError("invalid_response")
            return choice.message.content, {
                "input_tokens": n_in, "output_tokens": n_out, "cost_usd": self.price(n_in, n_out),
                "cost_kind": "tariff_times_usage", "finish_reason": choice.finish_reason,
                "response_model": answer.model,
                "reasoning_tokens": getattr(usage.completion_tokens_details, "reasoning_tokens", None)}
        except (AttributeError, IndexError, TypeError):
            raise ToolError("invalid_response") from None

    def _request(self, prompt, payload, schema):
        messages = [{"role": "system", "content": prompt},
                    {"role": "user", "content": json_bytes(payload).decode()}]
        request = dict(self.parameters, messages=messages, response_format=response_format(schema))
        estimate = len(self.encoding.encode_ordinary(json_bytes(request).decode()))
        return request, estimate

    def _ask(self, request, estimate, timeout):
        self.call_number += 1
        row = {"analysis_id": self.analysis_id, "call": self.call_number,
               "request_sha256": sha256(json_bytes(request))}
        try:
            if estimate > self.max_input_tokens:
                raise ToolError("input_too_large")
            content, usage = self._complete(request, timeout)
            usage.update(estimated_tokens=estimate, request_sha256=row["request_sha256"], call=self.call_number)
            row.update(content=content, usage=usage.copy())
            return content, usage
        except ToolError as exc:
            row["error"] = exc.code
            if exc.code == "rate_limit":
                row["retry_after"] = exc.retry_after
            raise
        finally:
            if self.responses_path and self.config.get("kind") != "recorded":
                append_row(self.responses_path, row)

    def choose(self, candidates, complaint, *, timeout):
        payload = {"candidates": candidates}
        if self.config.get("include_complaint"):
            payload["complaint"] = complaint[:1000]
        request, estimate = self._request(PROMPTS["diagnose"]["text"], payload, Steps)
        if estimate > self.max_input_tokens and "complaint" in payload:
            del payload["complaint"]
            request, estimate = self._request(PROMPTS["diagnose"]["text"], payload, Steps)
        content, usage = self._ask(request, estimate, timeout)
        valid = {item["step"] for item in candidates}
        try:
            steps = Steps.model_validate_json(content).steps
            if not set(steps) <= valid:
                raise ValueError
            steps, error = list(dict.fromkeys(steps)), None
        except (ValueError, TypeError):
            steps, error = [], "invalid_response"
        return {"steps": steps, "error": error,
                "usage": dict(usage, complaint_included="complaint" in payload)}

    def propose_reference(self, context, complaint, contract, *, timeout):
        payload = contract.payload(context, complaint, self.config)
        request, estimate = self._request(contract.prompt, payload, contract.schema)
        rows = payload.get("catalog", {}).get("rows", [])
        if estimate > self.max_input_tokens and rows:
            ranked = contract.rank(rows, context, complaint)
            payload["catalog_truncated"] = True
            rows[:] = []
            bare_request, bare = self._request(contract.prompt, payload, contract.schema)
            rows[:] = ranked
            if bare > self.max_input_tokens:
                # Не помещается даже без каталога: построчная обрезка ничего не даст (§6), отказываем сразу.
                rows[:] = []
                request, estimate = bare_request, bare
            while rows and estimate > self.max_input_tokens:
                del rows[-1]
                request, estimate = self._request(contract.prompt, payload, contract.schema)
        known = [row[0] for row in rows]
        content, usage = self._ask(request, estimate, timeout)
        try:
            proposal = contract.schema.model_validate_json(content)
            reference = contract.parse(proposal.model_dump_json(exclude_none=True), set(known))
            error = None
        except (ValueError, KeyError, TypeError):
            reference, error = None, "invalid_response"
        return {"reference": reference, "error": error,
                "usage": dict(usage, complaint_included="complaint" in payload,
                              catalog_rows=len(known), catalog_ids=known)}


class RecordedModel(HypothesisModel):
    """Используем исходный расход для тех же проверок бюджета. Сетевого клиента нет."""

    def __init__(self, config, base=Path.cwd()):
        path = base / config["responses"]
        super().__init__(dict(config, kind="recorded"), path)
        self.responses = {}
        for row in jsonl(path):
            key = row["analysis_id"], row["call"]
            if key in self.responses:
                raise ValueError(f"Дублируется запись {key}")
            self.responses[key] = row

    def _complete(self, request, timeout):
        key = self.analysis_id, self.call_number
        row = self.responses.get(key)
        if not row:
            raise ValueError(f"Нет записи для {self.analysis_id}, вызов {self.call_number}")
        if sha256(json_bytes(request)) != row["request_sha256"]:
            raise ValueError(f"Изменился запрос {key}")
        if row.get("error"):
            error = ToolError(row["error"])
            if "retry_after" in row:
                error.retry_after = row["retry_after"]
            raise error
        return row["content"], row["usage"].copy()
