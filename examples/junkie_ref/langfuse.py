"""Сверяем обезличенную запись Langfuse с исходным трейсом стенда."""

import json
from datetime import datetime
from math import isclose

from dotenv import dotenv_values

from benchmarks.analysis.prompts import VERSIONS
from benchmarks.analysis.upload import events, uid
from benchmarks.harness.adapters.junkie_telemetry import agent_fields, error_code, public_io
from benchmarks.harness.common import json_bytes


def langfuse_time(value):
    return datetime.fromisoformat(value).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def public_trace(trace):
    agent = agent_fields(trace)
    # При упаковке журнала к шагу инструмента добавляется вызов базы.
    for step in agent["spans"]:
        span = trace["spans"][step["name"]]
        db = span["metadata"].get("db", {}).get("query")
        if db:
            step["db"] = {"input": public_io(db.get("input")), "level": db.get("level"),
                          "status_message": error_code(db.get("status_message"))}
            status = span.get("output", {}).get("status")
            if status in ("ok", "error"):
                step["output"]["status"] = status
    return agent


def same_metadata(meta, expected):
    if expected is None:
        return meta is None
    if not isinstance(meta, dict):
        return False
    # Langfuse округляет доли миллисекунды и записывает 0.0 как 0.
    recorded = expected.copy()
    for key in ("duration_ms", "cost_usd"):
        if key in recorded:
            value = meta.get(key)
            if type(value) not in (int, float) or not isclose(value, recorded[key], rel_tol=1e-12):
                return False
            recorded[key] = value
    return json_bytes(meta) == json_bytes(recorded)


def same_span(actual, expected, project):
    if actual.get("projectId") != project:
        return False
    kind = "GENERATION" if expected.get("model") else "SPAN"
    if actual.get("type") != kind or actual.get("level") != expected.get("level", "DEFAULT"):
        return False
    if any(actual.get(k) != langfuse_time(expected[k]) for k in ("startTime", "endTime")):
        return False
    keys = ("id", "traceId", "parentObservationId", "input", "output",
            "statusMessage", "model", "promptName", "promptVersion")
    if any(json_bytes(actual.get(k)) != json_bytes(expected.get(k)) for k in keys):
        return False
    return same_metadata(actual.get("metadata"), expected.get("metadata"))


def linked_agent(row, trace, env_file):
    env = dotenv_values(env_file)
    project = env.get("LANGFUSE_AGENT_PROJECT_ID")
    session = row.get("sessionId")
    if not project or row.get("projectId") != project or not isinstance(session, str) or not session:
        raise ValueError("Проверьте проект и сессию Langfuse")
    host = env.get("LANGFUSE_HOST") or env.get("LANGFUSE_BASE_URL")
    if not host or not env.get("LANGFUSE_PROJECT_ID"):
        raise ValueError("В настройках нужны адрес Langfuse и ID проекта диагностики")
    link = f"{host}/project/{env['LANGFUSE_PROJECT_ID']}/traces/{session}"
    agent = public_trace(trace)
    agent["metadata"].update(trace_id=trace["trace_id"], analysis_id=session, analysis_url=link)
    return agent, project, session


def verify(row, trace, env_file, run):
    agent, project, session = linked_agent(row, trace, env_file)
    key = uid(session, trace["trace_id"])
    versions = json.loads(VERSIONS.read_bytes())
    batch = events(agent, key, run + "-agent", session, versions, agent=True)
    root = next(batch)["body"]
    root["timestamp"] = langfuse_time(root["timestamp"])
    if any(json_bytes(row.get(k)) != json_bytes(v) for k, v in root.items()):
        raise ValueError("Трейс Langfuse не совпал со снимком стенда")

    spans = row.get("observations")
    if not isinstance(spans, list) or len(spans) != len(agent["spans"]) + 1:
        raise ValueError("Набор шагов Langfuse отличается от записи")
    by_name = {s["name"]: s for s in spans if isinstance(s, dict) and isinstance(s.get("name"), str)}
    # Порядок в ответе Langfuse произвольный. В ID шага уже учтена его позиция при записи.
    for event in batch:
        expected = event["body"]
        if not same_span(by_name.get(expected["name"], {}), expected, project):
            raise ValueError(f"Не совпал шаг Langfuse {expected['name']}")
