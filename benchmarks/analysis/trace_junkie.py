"""Подготовка обезличенных событий Langfuse из сохранённых запусков Junkie."""
import argparse
from datetime import datetime, timezone
from pathlib import Path

from benchmarks.harness.adapters.junkie_live import JunkieLive
from benchmarks.harness.common import json_bytes, jsonl, sha256, text_sha256
from benchmarks.analysis.real_junkie import DATA, DOCUMENTS, SAMPLE, SOURCE_HASH


def digest(value):
    return sha256(json_bytes(value))


def fields(value) -> dict[str, object]:
    if value is None:
        return {"available": False}
    result = {"sha256": digest(value)}
    for key in ("action", "status", "limit", "doc_id", "result_doc_ids", "has_more"):
        if key in value:
            result[key] = value[key]
    if "query" in value:
        result["query_sha256"] = digest(value["query"])
    if "context" in value:
        result["turns"] = len(value["context"])
    if "filters" in value:
        result["filter_names"] = list(value["filters"])
        result["filters_sha256"] = digest(value["filters"])
    if "candidates" in value:
        result["candidate_doc_ids"] = [item["doc_id"] for item in value["candidates"]]
    return result


def agent_steps(trace) -> list[dict]:
    spans = []
    for name in sorted(trace["spans"], key=JunkieLive.description.steps.index):
        step = trace["spans"][name]
        metadata = step["metadata"]
        # В архиве у инструмента есть статус и прочитанные ID, но нет текста ответа.
        for call in metadata.get("attempts", [step]):
            inputs = call.get("input")
            outputs = fields(call.get("output"))
            if "status" in call:
                outputs["status"] = call["status"]
            spans.append({
                "name": name, "duration_ms": None, "error": "other" if call.get("status") == "error" else None,
                "input": fields(inputs), "output": outputs,
                "read": list(inputs or {}), "written": list(call.get("output") or {}),
                "read_doc_ids": call.get("read_doc_ids", []),
                "prompt_sha256": metadata.get("prompt_sha256"), "index_version": trace["metadata"]["index_version"],
            })
    return spans


def service_steps(report, agent, output, doc_ids) -> list[dict]:
    trace_id = agent["trace_id"]
    tools = {
        "get_trace": ({"trace_id": trace_id}, {"trace_id": trace_id, "steps": [s["name"] for s in agent["spans"]]},
                      ["trace_id"], ["trace"]),
        "read_source": ({}, {"doc_ids": doc_ids, "sha256": SOURCE_HASH}, ["trace"], ["source"]),
        "read_index": ({"version": agent["metadata"]["index_version"]}, {"available": False}, ["index_version"], []),
    }
    spans = []
    for event in report["events"]:
        inputs, outputs, reads, writes = tools[event["name"]]
        stats = {k: event[k] for k in ("name", "status", "error", "duration_ms", "input_tokens", "output_tokens", "cost_usd")}
        spans.append({**stats, "timing": "duration_only", "input": inputs, "output": outputs,
                      "read": reads, "written": writes, "remaining": None})
    findings = [{"step": item["step"], "reasons": item["reasons"]} for item in report["findings"]]
    evidence = [{"pointer": c["pointer"], "sha256": c["value_sha256"]} for c in report["citations"]]
    missing_times = {"timing": "unknown", "duration_ms": None, "error": None, "remaining": None}
    spans.append({**missing_times, "name": "rules", "input": {"advanced": True, "code_available": False},
                  "output": {"findings": findings, "missing": report["missing"]},
                  "read": ["trace", "source", "index"], "written": ["findings"]})
    spans.append({**missing_times, "name": "report", "input": {"citations": evidence, "findings": findings},
                  "output": output, "read": ["findings", "missing"], "written": ["report"]})
    return spans


def event_row(trace, report, key, doc_ids) -> dict[str, object]:
    if report["trace_id"] != trace["trace_id"] or not trace["trace_id"].endswith(key[2:]):
        raise ValueError(f"Нарушена связь трейса с отчётом {key}")
    trace_id = trace["trace_id"]
    timestamp = datetime.now(timezone.utc).isoformat()
    source = {k: trace["metadata"][k] for k in ("run_id", "run_git_commit", "git_sha", "index_version", "prompt_version")}
    source.update(timestamp_source="import", case_id=key)
    agent = {"trace_id": trace_id, "timestamp": timestamp, "duration_ms": None, "spans": agent_steps(trace),
             "metadata": dict(source, parsed_query=fields(trace["parsed_query"])),
             "input": fields(trace["session"]), "output": fields(trace["final"])}
    metadata = {k: report[k] for k in ("analysis_id", "mode", "duration_ms", "cost_usd", "replay_count",
                                       "limits", "termination", "status")}
    metadata.update(source, trace_id=trace_id, execution="import", repeat=1, steps=len(report["events"]),
                    intake_ms=None, rule=None, tool_errors=sum(e["status"] == "error" for e in report["events"]))
    output = {k: report[k] for k in ("root_step", "failure_type", "status", "termination", "secondary")}
    return {"name": "kt4-junkie", "analysis_id": report["analysis_id"], "trace_id": trace_id,
            "timestamp": timestamp, "metadata": metadata, "input": {"trace_id": trace_id}, "output": output,
            "spans": service_steps(report, agent, output, doc_ids), "agents": [agent]}


def export(path: Path) -> None:
    if text_sha256(DOCUMENTS) != SOURCE_HASH:
        raise ValueError("Изменился манифест документов")
    traces = jsonl(DATA / "traces.jsonl")
    reports = jsonl(DATA / "predictions.jsonl")
    doc_ids = list(JunkieLive(traces[0]).read_source())
    rows = [event_row(t, r, key, doc_ids) for t, r, key in zip(traces, reports, SAMPLE, strict=True)]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"".join(json_bytes(row) + b"\n" for row in rows))
    print(f"Подготовлено {len(rows)} разборов Junkie в {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="Путь к файлу JSONL")
    export(parser.parse_args().out)
