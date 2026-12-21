"""Разрешённые поля спанов JunkieRef. Содержимое документов остаётся на стенде."""
from ..common import json_bytes, sha256


def digest(value):
    return sha256(json_bytes(value))


def error_code(code):
    return code if code in (None, "timeout", "invalid_arguments", "unavailable", "not_found") else "other"


def public_io(value):
    if value is None:
        return {"available": False}
    result = {"sha256": digest(value)}
    for field in ("action", "doc_ids", "selected_ids", "count", "limit", "attempts", "has_more", "order_by"):
        if field in value and type(value[field]) in (int, str, bool, list):
            if field == "attempts" and type(value[field]) is not int:
                continue
            result[field] = value[field]
    if "filters" in value:
        result["filter_names"] = list(value["filters"])
    if "query" in value:
        result["query_sha256"] = digest(value["query"])
    if "context" in value:
        result["turns"] = len(value["context"])
    if "results" in value and not isinstance(value["results"], list):
        # Адаптер агента может вернуть не список (holdout H24). Пишем тип и хеш, текст не передаём.
        result["results_type"] = type(value["results"]).__name__
    elif "results" in value:
        result["results"] = [{"doc_id": item.get("doc_id"), "sha256": digest(item),
                              "snippet_sha256": digest(item.get("snippet")), "source_present": bool(item.get("source"))}
                             for item in value["results"]]
    if value.get("error"):
        result["error"] = error_code(value["error"])
    for key in ("data", "prompt"):
        if isinstance(value.get(key), dict):
            result[key] = public_io(value[key])
    return result


def agent_fields(trace):
    metadata = trace["metadata"]
    spans = []
    for name, span in trace["spans"].items():
        meta = span["metadata"]
        row = {"name": name, "input": public_io(span.get("input")), "output": public_io(span.get("output")),
               "read": list(span.get("input") or {}), "written": list(span.get("output") or {}),
               "duration_ms": span["duration_ms"], "error": error_code(span.get("status_message")),
               "read_doc_ids": meta.get("read_doc_ids", []), "index_version": meta.get("index_version"),
               "prompt_sha256": meta.get("prompt_version")}
        if "model" in span:
            params = {k: v for k, v in span["model_parameters"].items()
                      if k in ("seed", "temperature") and type(v) in (int, float)}
            row.update(model=span["model"], model_parameters=params,
                       prompt="parse" if name == "parse_query" else "answer",
                       cost_usd=span["cost_usd"], input_tokens=span["usage"]["input_tokens"],
                       output_tokens=span["usage"]["output_tokens"])
        spans.append(row)
    return {"trace_id": trace["trace_id"], "timestamp": trace["started_at"],
            "duration_ms": trace["duration_ms"], "spans": spans,
            "metadata": {k: metadata.get(k) for k in ("git_sha", "index_version", "config_hash")},
            "input": public_io(trace["session"]), "output": public_io(trace["final"])}
