"""Локальный импорт поисковых запусков Junkie и переходов из Langfuse."""

import json
from io import BytesIO
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile

from benchmarks.harness.adapters.junkie_live import import_trace
from benchmarks.harness.adapters.junkie_schema import SCHEMA
from benchmarks.harness.common import ROOT, json_bytes, sha256
from benchmarks.analysis.real_junkie import ARCHIVES, archive_bytes
from benchmarks.analysis.restore_path import records
from benchmarks.analysis.upload import uid

SESSION = ("id", "fixture_id", "query", "context", "user_id", "now", "timezone")


def pick(data, keys):
    return {k: data[k] for k in keys if k in data}


def history(turns):
    return [pick(turn, ("role", "content", "result_doc_ids", "has_more")) for turn in turns]


def arguments(data, keys):
    args = pick(data, keys)
    if "filters" in data:
        filters = pick(data["filters"], SCHEMA)
        for key in ("content_date", "uploaded_at"):
            if key in filters:
                filters[key] = pick(filters[key], ("event", "gte", "lt"))
        args["filters"] = filters
    return args


def model_step(raw):
    step = pick(raw, ("purpose", "prompt_sha256", "error", "invalid_field"))
    if "input" in raw:
        data = raw["input"]
        inputs = pick(data, ("query", "now", "timezone", "search_terms"))
        if "context" in data:
            inputs["context"] = history(data["context"])
        if "candidates" in data:
            inputs["candidates"] = [pick(c, ("doc_id", "title", "filename")) for c in data["candidates"]]
        step["input"] = inputs
    if "output" in raw:
        if "response_sha256" in raw:
            step["response_sha256"] = raw["response_sha256"]
            step["output_sha256"] = sha256(json_bytes(raw["output"]))
        step["output"] = arguments(raw["output"], (
            "action", "query", "order_by", "open_first", "doc_id", "question", "reason"))
    return step


def tool_call(raw):
    if raw["name"] not in ("search_documents", "get_document"):
        raise ValueError("Неизвестный инструмент Junkie")
    call = pick(raw, ("name", "status", "read_doc_ids", "duration_ms", "filename_fallback",
                      "error_code", "failure_reason", "status_message"))
    call["arguments"] = arguments(raw["arguments"], ("query", "order_by", "limit", "doc_id"))
    if "output" in raw:
        call["output"] = pick(raw["output"], ("result_doc_ids", "has_more", "after_filters"))
    return call


def normalize(row, session, run):
    if session.get("id", row["id"]) != row["id"]:
        raise ValueError("Запрос и запись поиска относятся к разным случаям")
    raw = row["trace"]
    steps = [model_step(s) for s in raw.get("model_steps", [])]
    calls = [tool_call(c) for c in raw["calls"]]
    clean = pick(row, ("id", "status", "action", "result_doc_ids", "has_more", "error_code"))
    clean["trace"] = {"calls": calls, "model_steps": steps, "metadata": raw.get("metadata", {})}
    clean["parsed_query"] = arguments(row["parsed_query"], ("order_by",)) if row.get("parsed_query") else None
    session = pick(session, SESSION)
    session["context"] = history(session["context"])
    trace = import_trace(clean, session, run)
    trace["metadata"]["fixture_id"] = session.get("fixture_id")
    params = run.get("parameters")
    model = run.get("model") or (params.get("model") if isinstance(params, dict) else None)
    if isinstance(model, str) and model.strip():
        # /metadata входит в контрольные суммы архивного повтора.
        trace["agent_model"] = model.strip()
    cards = [pick(c, ("doc_id", "title", "snippet")) for c in row.get("results", [])]
    if cards and [c.get("doc_id") for c in cards] == row.get("result_doc_ids"):
        trace["cards"] = cards
    trace["model_steps"] = steps
    trace["calls"] = calls
    trace["complete"] = raw.get("complete") is True
    for step in steps:
        if step["purpose"] == "choose" and "input" in step:
            trace["spans"]["choose"]["input"] = step["input"]
    # Вызовы хранятся по порядку. В каждом спане видны номера его попыток в общем списке.
    for name, span in trace["spans"].items():
        attempts = span["metadata"].get("attempts", [])
        matches = [(i, call) for i, call in enumerate(calls) if call["name"] == name]
        for attempt, (i, call) in zip(attempts, matches, strict=True):
            attempt.update(call_index=i, **{k: v for k, v in call.items() if k not in ("arguments", "name")})
    return trace


def load(archives: Path, version="02"):
    name = f"full-{version}"
    if name not in ARCHIVES:
        raise ValueError("Ожидается версия 01 или 02")
    with ZipFile(BytesIO(archive_bytes(name, Path(archives)))) as archive:
        run = json.loads(archive.read("junkie/run.json"))
        sessions = {}
        for case in map(json.loads, archive.read("junkie/cases.jsonl").splitlines()):
            if case["fixture_id"] == "base":
                sessions[case["id"]] = pick(case, SESSION)
        rows = map(json.loads, archive.read("junkie/search.jsonl").splitlines())
        return [normalize(r, sessions[r["id"]], run) for r in rows if r["id"] in sessions]


def read(path: Path):
    return from_record(json.loads(Path(path).read_text(encoding="utf-8")))


def from_record(data):
    if not isinstance(data, dict) or set(data) != {"run", "session", "row"}:
        raise ValueError("Нужен один JSON с полями run, session и row")
    try:
        return normalize(data["row"], data["session"], data["run"])
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Проверьте поля записи Junkie") from exc


def lookup(archives: Path, trace_id: str, version=None):
    key = trace_id.strip()
    versions = ("02", "01") if "/" in key or len(key) == 32 else ("02",)
    if version:
        versions = (version,)
    traces = [t for v in versions for t in load(archives, v)]
    return select(traces, key)


def select(traces, trace_id):
    key = trace_id.strip()
    link = "://" in key
    if link:
        path = urlsplit(key).path.rstrip("/")
        if "/traces/" not in path:
            raise ValueError("В ссылке нет ID трейса Langfuse")
        key = path.rsplit("/", 1)[-1]
    linked = set()
    if len(key) == 32:
        for row in records(ROOT / "benchmarks/analysis/logs/junkie.jsonl.gz"):
            source = row["trace_id"]
            analysis = row["analysis_id"]
            if key in (analysis, uid(analysis, source)):
                linked.add(source)
    matches = []
    for trace in traces:
        source = trace["trace_id"]
        if source in linked or (not link and key in (source, source.rsplit("/", 1)[-1])):
            matches.append(trace)
    if len(matches) != 1:
        raise ValueError(f"Для {key} найдено трейсов: {len(matches)}. Укажите полный ID")
    return matches[0]
