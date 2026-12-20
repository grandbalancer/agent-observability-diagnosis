"""Приведение трассы к последовательности вызовов и чтение кода на версии запуска."""

import re
import subprocess
from pathlib import Path

from pydantic import BaseModel, Field, model_validator

from kt3.common import json_bytes, sha256
from kt3.evidence import resolve


class Link(BaseModel, extra="forbid"):
    source: str
    target: str
    category: str


class Violation(BaseModel, extra="forbid"):
    when: dict[str, str] = Field(min_length=1)
    category: str
    next_check: str


class Profile(BaseModel, extra="forbid"):
    name: str
    guidance: str
    taxonomy: dict[str, str] = Field(min_length=1)
    fields: dict[str, str] = {}
    call: dict[str, str] = {}
    source: dict[str, tuple[int, int]] = {}
    tools: list[str] = []
    links: list[Link] = []
    violations: list[Violation] = []
    terminal_error: str | None = None

    @model_validator(mode="after")
    def validate_rules(self):
        for rule in self.violations:
            if rule.category not in self.taxonomy or not all(k.startswith("/") for k in rule.when):
                raise ValueError("Проверьте категорию и пути полей в правиле")
        for check in self.links:
            if not re.fullmatch(r"/steps/(0|[1-9][0-9]*)/(input|output)(/.*)?", check.target):
                raise ValueError(f"Неверный путь {check.target}")
            if check.category not in self.taxonomy:
                raise ValueError(f"В таксономии нет {check.category}")
        if self.terminal_error is not None and self.terminal_error not in self.taxonomy:
            raise ValueError(f"В таксономии нет {self.terminal_error}")
        return self


def field(obj, pointer, default=None):
    try:
        return resolve(obj, pointer)
    except (KeyError, IndexError, TypeError):
        return default


def normalize(row, profile):
    paths = {"id": "/trace_id", "sha": "/metadata/git_sha", "query": "/query",
             "steps": "/steps", "final": "/final"} | profile.fields
    fields = {"name": "/name", "input": "/input", "output": "/output", "error": "/error"} | profile.call
    if set(paths) != {"id", "sha", "query", "steps", "final"} or set(fields) != {"name", "input", "output", "error"}:
        raise ValueError("Проверьте имена полей в профиле")
    trace = {key: field(row, path) for key, path in paths.items()}
    if not isinstance(trace["id"], str) or not trace["id"] or not isinstance(trace["steps"], list):
        raise ValueError("Нужны ID трейса и массив шагов")
    steps = []
    for i, item in enumerate(trace["steps"], 1):
        call = {key: field(item, path) for key, path in fields.items()}
        if not isinstance(call["name"], str) or not call["name"]:
            raise ValueError(f"Не задано имя шага {i}")
        call["error"] = call["error"] is True or call["error"] == "ERROR"
        steps.append(call)
    return dict(trace, steps=steps)


def original_path(profile, path):
    parts = path.split("/")
    if parts[1] == "steps" and len(parts) >= 4:
        steps = profile.fields.get("steps", "/steps")
        attr = profile.call.get(parts[3], "/" + parts[3])
        return f"{steps}/{parts[2]}{attr}" + "".join("/" + k for k in parts[4:])
    return profile.fields.get(parts[1], "/" + parts[1]) + "".join("/" + k for k in parts[2:])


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


def model_data(trace, profile, complaint, files):
    code = {name: "\n".join(f"{i} {s}" for i, s in enumerate(src["lines"], src["start"]))
            for name, src in files.items()}
    steps = [dict(step=i, **call) for i, call in enumerate(trace["steps"], 1)]
    return {"instructions": profile.guidance, "taxonomy": profile.taxonomy, "tools": profile.tools,
            "query": trace["query"], "complaint": complaint, "steps": steps, "final": trace["final"],
            "source": code}


def digest(value):
    return sha256(json_bytes(value))
