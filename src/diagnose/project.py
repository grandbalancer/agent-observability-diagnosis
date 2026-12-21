"""Поля, операции и правила одного проекта."""

import re
import subprocess
from copy import deepcopy
from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field, JsonValue, field_validator, model_serializer, model_validator

from .common import json_bytes, sha256

FIELDS = {"id": "/trace_id", "sha": "/metadata/git_sha", "query": "/query",
          "steps": "/steps", "final": "/final"}
CALL = {"name": "/name", "input": "/input", "output": "/output", "error": "/error"}


def tokens(path):
    if not path.startswith("/") or re.search(r"~(?![01])", path):
        raise ValueError(f"Проверьте JSON Pointer {path!r}")
    return [s.replace("~1", "/").replace("~0", "~") for s in path[1:].split("/")]


def field(obj, pointer, default=None):
    for part in tokens(pointer):
        if isinstance(obj, dict) and part in obj:
            obj = obj[part]
        elif isinstance(obj, list) and re.fullmatch(r"0|[1-9][0-9]*", part) and int(part) < len(obj):
            obj = obj[int(part)]
        else:
            return default
    return obj


class Link(BaseModel, extra="forbid"):
    source: str
    target: str
    category: str
    next_check: str = ""
    match: tuple[str, str] | None = None
    outcome: str | None = None

    @model_validator(mode="after")
    def check_paths(self):
        left, right = tokens(self.source), tokens(self.target)
        if len(right) < 3 or right[0] != "steps" or right[2] not in {"input", "output"}:
            raise ValueError("Укажите вход или выход шага в target")
        if left[0] != "query" and not (len(left) >= 3 and left[0] == "steps" and left[2] in {"input", "output"}):
            raise ValueError("Для сравнения нужен вопрос или значение предыдущего шага")
        if self.match and (left[0] != "steps" or any(tokens(p)[0] not in CALL for p in self.match)):
            raise ValueError("Для связи по ключу нужны два шага и пути к ключам")
        if self.outcome is not None and tokens(self.outcome)[0] not in {"state", "final"}:
            raise ValueError("Для повтора нужен критерий по final или state")
        return self


class Violation(BaseModel, extra="forbid"):
    when: dict[str, JsonValue] = Field(min_length=1)
    recovered_when: dict[str, JsonValue] | None = Field(default=None, min_length=1)
    category: str
    next_check: str
    step: str | None = None


class Confirmation(BaseModel, extra="forbid", strict=True):
    runs: int = Field(default=7, ge=1, le=15)
    high: int = 6
    low: int = 1

    @model_validator(mode="after")
    def thresholds(self):
        if not 0 <= self.low < self.high <= self.runs:
            raise ValueError("Для подтверждения нужно 0 <= low < high <= runs")
        return self

    def sufficient(self) -> bool:
        if self.high == self.runs and self.low == 0:
            return self.runs >= 3
        return self.runs >= 5 and self.high >= self.runs - 1 and self.low <= 1


class Profile(BaseModel, extra="forbid"):
    name: str = Field(min_length=1)
    guidance: str = ""
    policy: str = ""
    success_criteria: str = ""
    taxonomy: dict[str, str] = Field(min_length=1)
    fields: dict[str, str] = {}
    call: dict[str, str] = {}
    order_by: str | list[str] | None = None
    error_values: list[JsonValue] = [True, "ERROR"]
    source: dict[str, tuple[int, int]] = {}
    reference_steps: list[str] = []
    tools: list[str] = []
    redact: list[str] = []
    links: list[Link] = []
    violations: list[Violation] = []
    terminal_error: str | None = None
    confirmation: Confirmation = Confirmation()

    @model_serializer(mode="wrap")
    def serialize(self, handler):
        # Для старых профилей сохраняем прежний хеш, в том числе при повторе по записям.
        data = handler(self)
        if not self.redact:
            data.pop("redact", None)
        return data

    @field_validator("redact")
    @classmethod
    def check_redaction(cls, paths: list[str]) -> list[str]:
        for path in paths:
            parts = tokens(path)
            if parts[0] in {"query", "final"} or path in {"/complaint", "/source"}:
                continue
            if len(parts) < 3 or parts[0] != "steps" or not parts[1] or parts[2] not in {"input", "output"}:
                raise ValueError("Для redact укажите /query, /final, /complaint, /source или путь к входу или выходу шага")
        return paths

    @model_validator(mode="after")
    def validate_rules(self):
        if self.fields.keys() - FIELDS.keys() - {"runner_sha256", "state"} or self.call.keys() - CALL.keys() - {"id"}:
            raise ValueError("Проверьте имена полей в fields и call")
        if any(not name.strip() or not text.strip() for name, text in self.taxonomy.items()):
            raise ValueError("Каждому виду сбоя нужны код и описание")
        for path in [*self.fields.values(), *self.call.values()]:
            tokens(path)
        if self.order_by is not None and not self.order_by:
            raise ValueError("Укажите поле для определения порядка шагов")
        for path in self.order_fields:
            tokens(path)
        for rule in self.violations:
            for path in [*rule.when, *(rule.recovered_when or {})]:
                tokens(path)
        categories = {rule.category for rule in self.violations + self.links}
        if self.terminal_error is not None:
            categories.add(self.terminal_error)
        if missing := categories - self.taxonomy.keys():
            raise ValueError(f"В таксономии нет {', '.join(sorted(missing))}")
        return self

    @property
    def order_fields(self):
        return [self.order_by] if isinstance(self.order_by, str) else self.order_by or []


def order_value(value):
    if type(value) in (float, int):
        return value
    if isinstance(value, str):
        try:
            moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if moment.tzinfo:
                return moment.timestamp()
        except (ValueError, OverflowError, OSError):
            pass
    raise ValueError("В order_by нужен номер или время с часовым поясом")


def prepare_trace(row, profile):
    """Сохраняем исходные позиции, чтобы сортировка не изменила ссылки на трейс."""
    if not isinstance(row, dict):
        raise TypeError("Ожидается объект с данными одного вызова")
    trace = {k: field(row, p) for k, p in (FIELDS | profile.fields).items()}
    if "state" in row and "state" not in trace:
        trace["state"] = row["state"]
    items = trace["steps"]
    if not isinstance(trace["id"], str) or not trace["id"].strip() or not isinstance(items, list) or not items:
        raise ValueError("Нужны ID трейса и непустой массив шагов")
    if not all(isinstance(item, dict) for item in items):
        raise ValueError("Каждый шаг должен быть объектом")
    indices = list(range(len(items)))
    if profile.order_fields:
        keys = [tuple(order_value(field(item, p)) for p in profile.order_fields) for item in items]
        indices.sort(key=keys.__getitem__)
        if len(set(keys)) < len(keys):
            trace["order_ambiguous"] = True
    steps = []
    errors = [json_bytes(value) for value in profile.error_values]
    for i in indices:
        call = {k: field(items[i], profile.call.get(k, p)) for k, p in CALL.items()}
        if not isinstance(call["name"], str) or not call["name"].strip():
            raise ValueError(f"Не задано имя шага {i + 1}")
        call["error"] = json_bytes(call["error"]) in errors
        steps.append(call)
    return dict(trace, steps=steps), indices


def normalize(row, profile):
    return prepare_trace(row, profile)[0]


def original_path(profile, path, indices=None):
    parts = path.split("/")
    if parts[1] == "steps" and len(parts) >= 3:
        base = profile.fields.get("steps", FIELDS["steps"])
        position = indices[int(parts[2])] if indices is not None else parts[2]
        if len(parts) == 3:
            return f"{base}/{position}"
        attr = profile.call.get(parts[3], "/" + parts[3])
        return f"{base}/{position}{attr}" + "".join("/" + k for k in parts[4:])
    return (FIELDS | {"state": "/state"} | profile.fields)[parts[1]] + "".join("/" + k for k in parts[2:])


def snapshot(repo, revision, paths):
    if not paths:
        return {}, None
    if not repo or not isinstance(revision, str) or not re.fullmatch("[0-9a-f]{40}", revision):
        return {}, "Нет репозитория или полного git_sha"
    files = {}
    for name, (start, end) in paths.items():
        if (Path(name).is_absolute() or ".." in Path(name).parts or ":" in name
                or not 1 <= start <= end or end - start >= 500):
            raise ValueError(f"Проверьте путь и границы фрагмента {name}")
        try:
            raw = subprocess.check_output(
                ["git", "--no-replace-objects", "-C", str(repo), "show", f"{revision}^{{commit}}:{name}"],
                stderr=subprocess.DEVNULL, timeout=10)
            lines = raw.decode().splitlines()
        except (subprocess.SubprocessError, OSError, UnicodeError):
            return {}, f"Не удалось прочитать {name} на версии из трейса"
        if end > len(lines):
            return {}, f"Фрагмент {name} выходит за границы файла"
        files[name] = {"sha256": sha256(raw), "start": start, "lines": lines[start - 1:end]}
    return files, None


def redaction_targets(data, pointer: str):
    """Ищем поля после приведения трейса к схеме проекта."""
    def walk(value, path):
        if not isinstance(value, (dict, list)):
            return
        items = value.items() if isinstance(value, dict) else enumerate(value)
        for key, child in items:
            named = value is data["steps"] and path[0] == child["name"]
            if path[0] not in ("*", str(key)) and not named:
                continue
            if len(path) == 1:
                if child is not None:
                    yield value, key
            else:
                yield from walk(child, path[1:])

    yield from walk(data, tokens(pointer))


def private_values(value):
    if isinstance(value, dict):
        yield from (key for key in value if key)
        value = list(value.values())
    if isinstance(value, list):
        for item in value:
            yield from private_values(item)
    elif type(value) in (str, int, float) and value != "":
        yield str(value)


def redact_fields(data, paths: list[str]):
    """Правила и повторы работают с оригиналом. Очищаем только копию для модели."""
    data = deepcopy(data)
    secrets = set()

    for path in paths:
        for parent, key in redaction_targets(data, path):
            secrets.update(private_values(parent[key]))
            parent[key] = None

    # Одно и то же значение встречается в разных шагах и в тексте жалобы.
    literals = sorted(secrets, key=len, reverse=True)

    def clean(value):
        if isinstance(value, dict):
            return {key: clean(child) for key, child in value.items() if not any(s in key for s in literals)}
        if isinstance(value, list):
            return [clean(child) for child in value]
        if type(value) in (str, int, float) and str(value) in secrets:
            return None
        if isinstance(value, str):
            for literal in literals:
                value = value.replace(literal, "…")
        return value

    for key in ("query", "final", "complaint", "source"):
        data[key] = clean(data[key])
    for step in data["steps"]:
        for key in ("input", "output", "name"):
            step[key] = clean(step[key])
    return data


def model_data(trace, profile, complaint, files, *, failed_check=False):
    code = {name: "\n".join(f"{i} {s}" for i, s in enumerate(src["lines"], src["start"]))
            for name, src in files.items()}
    steps = [dict(step=i, **call) for i, call in enumerate(trace["steps"], 1)]
    instructions = profile.guidance
    if profile.policy:
        instructions += "\n\nРегламент команды\n" + profile.policy
    if profile.success_criteria:
        instructions += "\n\nПо каким условиям команда оценивает результат\n" + profile.success_criteria
    data = {"instructions": instructions, "taxonomy": profile.taxonomy, "tools": profile.tools,
            "query": trace["query"], "complaint": complaint, "steps": steps, "final": trace["final"],
            "source": code}
    if failed_check:
        data["failed_check"] = True
    return redact_fields(data, profile.redact) if profile.redact else data


def digest(value):
    return sha256(json_bytes(value))
