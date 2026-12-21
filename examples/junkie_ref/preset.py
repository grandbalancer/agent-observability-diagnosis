"""По ID стенд восстанавливает окружение запуска. Диагноз строится заново."""

import json
from copy import deepcopy
from pathlib import Path

from pydantic import BaseModel

from diagnose.common import TraceUnavailable
from benchmarks.harness.adapters.junkie_ref import Sandbox
from benchmarks.harness.adapters.junkie_reference import CURRENT_ENGINE
from benchmarks.harness.agent import JunkieRef
from benchmarks.harness.common import json_bytes, sha256
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.preflight import check_public_trace
from benchmarks.harness.score import OBSERVATIONS
from benchmarks.harness.suite import run_id, same_agent

from .langfuse import verify

PLAN_SHA256 = "e9eb4f7c56368b23664f3f898e24f839d471583502ed6ac72f49ee1331b1bfd5"


class Options(BaseModel, extra="forbid"):
    run: Path
    corpus: Path
    cache: Path | None = None
    agent_env: Path | None = None
    live_model: Path | None = None


def checked(path, expected):
    data = path.read_bytes()
    if sha256(data) != expected:
        raise ValueError(f"Не совпала контрольная сумма файла {path.name}")
    return data


def replay_plan(summary):
    """Только настройки песочницы. Разметка нужна при подготовке плана."""
    header, *rows = checked(Path(__file__).with_name("plan.jsonl"), PLAN_SHA256).splitlines()
    if json.loads(header)["service_dev_sha256"] != summary["service_dev_sha256"]:
        raise ValueError("План повтора подготовлен для другого набора запусков")
    return {row["id"]: row for row in map(json.loads, rows)}


def check_snapshot(sandbox, snapshot, variant):
    saved = snapshot["trace"]["metadata"]
    actual = sandbox.trace["metadata"]
    if not same_agent(saved.get("git_sha"), actual.get("git_sha")):
        raise TraceUnavailable("Код стенда изменился с момента записи")
    if any(saved.get(k) != actual.get(k) for k in ("config_hash", "index_version")):
        raise TraceUnavailable("Настройки или версия индекса отличаются от записи")
    source = sandbox.read_source() if variant.get("source_access", True) else None
    if source != snapshot["source_manifest"]:
        raise TraceUnavailable("Источник изменился с момента записи")
    index = sandbox.read_index(saved["index_version"]) if variant.get("index_snapshot", True) else None
    if index != snapshot["index_snapshot"]:
        raise TraceUnavailable("Индекс изменился с момента записи")


class Preset:
    reasons = OBSERVATIONS

    @staticmethod
    def labels(trace, item):
        path = "/trace/spans/" + item["step"]
        reasons = item["reasons"]
        if "changed_context" in reasons:
            size = len(trace["session"].get("context") or [])
            return {"/trace/session/context": f"Реплик в диалоге {size}",
                    path + "/output/context": "История в промпте"}
        if "changed_tool_arguments" in reasons:
            return {path + "/input/filters": "Фильтры на входе инструмента",
                    path + "/metadata/db/query/input": "Запрос к базе"}
        if "masked_db_error" in reasons:
            return {path + "/metadata/db/query/status_message": "Ошибка базы",
                    path + "/output/status": "Что вернул инструмент"}
        return {}

    @staticmethod
    def explain(trace, item):
        reasons = item["reasons"]
        span = trace["spans"].get(item["step"], {})
        if "changed_context" in reasons and trace["session"].get("context") and span.get("output", {}).get("context") == []:
            return "В промпт не попала история диалога"
        if "changed_tool_arguments" in reasons:
            before = span.get("input", {}).get("filters", {})
            after = span.get("metadata", {}).get("db", {}).get("query", {}).get("input", {}).get("filters")
            if before and after == {}:
                return "Инструмент получил фильтры, но отправил запрос в базу без них"
        if "masked_db_error" in reasons:
            return "База вернула ошибку, а инструмент сообщил об успехе"
        return ""

    def __init__(self, options: dict, base: Path):
        config = Options.model_validate(options)
        folder = base / config.run
        self.run = run_id(folder.name)
        self.agent_env = base / config.agent_env if config.agent_env else None
        self.model = None
        if config.live_model:
            from benchmarks.harness.model import HypothesisModel
            self.model = HypothesisModel(json.loads((base / config.live_model).read_bytes()))
        summary = json.loads((folder / "summary.json").read_bytes())
        self.inspect_documents = summary.get("verify_source", False)
        corpus = Corpus(base / config.corpus, base / config.cache if config.cache else None)
        self.agent = JunkieRef(corpus)
        if corpus.digest != summary["corpus_sha256"]:
            raise ValueError("Корпус не совпадает с записью стенда")
        if not same_agent(summary["agent_code_fingerprint"], self.agent.version):
            raise ValueError("Версия агента не совпадает с записью стенда")

        plan = replay_plan(summary)
        manifest = json.loads(checked(folder / "trace-hashes.json", summary["trace_manifest_sha256"]))
        if manifest.keys() - plan.keys():
            raise ValueError("В плане повтора нет части запусков стенда")
        self.runs = {}
        self.ids = {}
        for name, fingerprint in manifest.items():
            setup = plan[name]
            snapshot = json.loads(checked(folder / "traces" / f"{name}.json", fingerprint))
            trace = snapshot["trace"]
            check_public_trace(trace)
            key = trace["trace_id"]
            if key in self.runs:
                raise ValueError("Повторяется ID трейса")
            self.ids[name] = key
            self.runs[key] = snapshot, setup["fixture_id"], tuple(setup["faults"]), setup["variant"]

    def evidence_data(self, trace_id):
        snapshot = self.runs[trace_id][0]
        return {k: snapshot[k] for k in ("lookups", "code_reference") if k in snapshot}

    def open(self, row: dict | None, *, trace_id: str | None, complaint: str):
        if row is None:
            trace_id = self.ids.get(trace_id, trace_id)
        else:
            source = row.get("metadata") if self.agent_env else row
            trace_id = source.get("trace_id") if isinstance(source, dict) else None
        if not isinstance(trace_id, str) or trace_id not in self.runs:
            raise TraceUnavailable("В записи стенда нет такого трейса")
        snapshot, fixture_id, faults, variant = self.runs[trace_id]
        trace = snapshot["trace"]
        if row is not None:
            if self.agent_env:
                verify(row, trace, self.agent_env, self.run)
            elif json_bytes(row) != json_bytes(trace):
                raise ValueError("Переданный трейс отличается от записи стенда")

        metadata = trace["metadata"]
        request = dict(trace["session"], fixture_id=fixture_id, user_id=metadata["user_id"],
                       now=metadata["now"], timezone=metadata["timezone"])
        sandbox = Sandbox(self.agent, request, faults, variant=variant,
                          verify_source=self.inspect_documents, engine=CURRENT_ENGINE)
        check_snapshot(sandbox, snapshot, variant)
        sandbox.trace = deepcopy(trace)
        return trace_id, sandbox, self.model
