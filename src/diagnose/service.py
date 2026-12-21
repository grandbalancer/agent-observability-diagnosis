"""Одна конфигурация проекта для Python, командной строки и HTTP."""

import json
import os
import re
from dataclasses import dataclass, field as default_field
from importlib import import_module
from pathlib import Path

from pydantic import BaseModel, Field, JsonValue, StrictBool

from .common import TraceUnavailable, jsonl, write_json, write_text
from .core import Analyzer
from .hooks import Adapter
from .preset import Preset, analyze_preset
from .langfuse import fetch, trace_url
from .model import ChatModel, cache, client
from .project import FIELDS, Profile, digest, field
from .report import markdown
from .view import html


class Settings(BaseModel, extra="forbid"):
    profile: Profile
    examples: dict[str, str] = {}
    traces: Path | None = None
    langfuse: Path | None = None
    repo: Path | None = None
    runner: Path | list[str] | None = None
    timeout: float = Field(default=30, gt=0, allow_inf_nan=False)
    recorded: Path | None = None
    model: Path | ChatModel | None = None
    handoff: Path | ChatModel | None = None
    live: StrictBool = False
    adapter: str | None = None
    preset: str | None = None
    options: dict[str, JsonValue] = {}


def expand(value):
    if isinstance(value, str):
        try:
            return re.sub(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}", lambda m: os.environ[m[1]], value)
        except KeyError as exc:
            raise ValueError(f"Задайте переменную окружения {exc.args[0]}") from None
    if isinstance(value, dict):
        return {k: expand(v) for k, v in value.items()}
    if isinstance(value, list):
        return [expand(v) for v in value]
    return value


def read_project(path):
    data = json.loads(path.read_bytes())
    if not isinstance(data, dict):
        raise TypeError("Настройки проекта должны быть объектом")
    if "profile" not in data:
        return Profile.model_validate(data), {}
    profile = data.pop("profile")
    if isinstance(profile, str):
        profile = json.loads((path.resolve().parent / expand(profile)).read_bytes())
    return Profile.model_validate(profile), data


def settings(path):
    profile, data = read_project(path)
    config = Settings(profile=profile, **expand(data))
    base = path.resolve().parent
    for name, value in config:
        if isinstance(value, Path):
            setattr(config, name, (base / value).resolve())
    if isinstance(config.runner, list):
        if not config.runner or not config.runner[0]:
            raise ValueError("Пустая команда повтора")
        config.runner = [str((base / arg).resolve()) if arg.startswith(("./", "../")) else arg
                         for arg in config.runner]
    if config.traces and config.langfuse:
        raise ValueError("Выберите один источник для поиска трейса по ID")
    if config.preset and config.adapter:
        raise ValueError("Выберите пресет или адаптер")
    if config.options and not (config.adapter or config.preset):
        raise ValueError("Укажите адаптер или пресет для настроек options")
    return config


def load_adapter(name, options, base):
    module, sep, factory = name.partition(":")
    if not module or not sep or not factory:
        raise ValueError("Имя адаптера задаётся в виде module:factory")
    try:
        create = getattr(import_module(module), factory)
    except (ImportError, AttributeError) as exc:
        raise ValueError(f"Не удалось загрузить адаптер {name}") from exc
    return create(options, base)


def read_rows(path):
    if path.suffix == ".jsonl":
        return jsonl(path)
    data = json.loads(path.read_bytes())
    return data if isinstance(data, list) else [data]


@dataclass
class Project(Analyzer):
    adapter: Adapter | None = None
    preset: Preset | None = None
    traces: Path | None = None
    langfuse: Path | None = None
    examples: dict[str, str] = default_field(default_factory=dict)

    @classmethod
    def load(cls, path: Path, *, repo=None, runner=None, recorded=None, model_config=None, live=False):
        config = settings(Path(path))
        if config.preset:
            if config.profile.redact:
                raise ValueError("Поля для маскирования задаёт пресет. Он не применяет redact из общего профиля.")
            if any((repo, runner, recorded, model_config, live, config.runner, config.live, config.repo,
                    config.recorded, config.model, config.handoff)):
                raise ValueError("Для пресета окружение и модель задаются в options")
            preset = load_adapter(config.preset, config.options, Path(path).resolve().parent)
            return cls(config.profile, preset=preset, traces=config.traces,
                       langfuse=config.langfuse, examples=config.examples)
        if live and recorded:
            raise ValueError("Выберите записанные ответы или запрос к модели")
        if recorded:
            config.live = False
        if live:
            config.recorded = None
        records = recorded or config.recorded
        if records and (live or config.live):
            raise ValueError("В проекте одновременно включены два источника ответов")
        if records and not records.is_file():
            raise ValueError("Файл ответов не найден")
        model = client(model_config or config.model) if live or config.live else None
        adapter = None
        if config.adapter:
            adapter = load_adapter(config.adapter, config.options, Path(path).resolve().parent)
            if getattr(adapter, "live", False):
                if model or records:
                    raise ValueError("Модель для проверки уже подключена в адаптере")
                if config.profile.redact:
                    raise ValueError("Маскирование нужно выполнить до передачи данных в адаптер")
        handoff = None
        if config.handoff and (model or getattr(adapter, "live", False)):
            handoff = client(config.handoff)
        return cls(config.profile, repo=repo or config.repo, runner=runner or config.runner, timeout=config.timeout,
                   handoff_model=handoff,
                   records=cache(records) if records else None, model=model, adapter=adapter,
                   traces=config.traces, langfuse=config.langfuse, examples=config.examples)

    def select(self, rows, trace_id):
        pointer = self.profile.fields.get("id", FIELDS["id"])
        matches = [r for r in rows if field(r, pointer) == trace_id]
        if not matches:
            raise TraceUnavailable("В файле нет трейса с таким ID.")
        if len(matches) != 1:
            raise ValueError("По ID нужен ровно один трейс")
        return matches[0]

    def source_row(self, row, trace_id):
        if (row is None) == (trace_id is None):
            raise ValueError("Укажите трейс или его ID")
        if trace_id is not None:
            if self.traces:
                row = self.select(read_rows(self.traces), trace_id)
            elif self.langfuse:
                row = fetch(trace_id, self.langfuse)
        return row

    def load_trace(self, row=None, *, trace_id=None, complaint=""):
        row = self.source_row(row, trace_id)
        inspection = None
        if self.adapter:
            inspection = self.adapter.inspect(row, trace_id=trace_id if row is None else None, complaint=complaint)
            row = inspection.trace
        if row is None:
            raise ValueError("В проекте нет источника для поиска по ID")
        return row, inspection

    def analyze(self, row=None, *, trace_id=None, complaint="", failed_check=False, analysis_id=None):
        try:
            result = self._analyze(row, trace_id, complaint, failed_check, analysis_id)
            if trace_id and self.langfuse:
                result["trace_url"] = trace_url(trace_id, self.langfuse)
            return result
        except TraceUnavailable as exc:
            if trace_id is None:
                raise
            return {"trace_id": trace_id, "analysis_id": analysis_id, "complaint": complaint,
                    "project": self.profile.name, "profile_sha256": digest(self.profile.model_dump(mode="json")),
                    "status": "unresolved", "root_step": None, "failure_type": None, "missing": [str(exc)],
                    "trace_sha256": None, "git_sha": None, "files": {}, "steps": [], "findings": [],
                    "observation": "", "next": "", "model_key": None, "usage": None,
                    "replay": None, "verification": None}

    def _analyze(self, row, trace_id, complaint, failed_check, analysis_id):
        if self.preset:
            if failed_check:
                raise ValueError("Пресет сам проверяет исход запуска")
            row = self.source_row(row, trace_id)
            return analyze_preset(self.preset, self.profile, row, trace_id if row is None else None,
                                  complaint, analysis_id)
        row, inspection = self.load_trace(row, trace_id=trace_id, complaint=complaint)
        report = self.run(row, complaint, inspection, failed_check=failed_check)
        if analysis_id:
            report["analysis_id"] = analysis_id
            if "contract" in report:
                report["contract"]["analysis_id"] = analysis_id
        return report


def save_report(report, profile, directory: Path):
    text = markdown(report, profile)
    page = html([report], profile, text=text)
    write_json(directory / "report.json", report)
    write_text(directory / "report.md", text)
    write_text(directory / "report.html", page)
