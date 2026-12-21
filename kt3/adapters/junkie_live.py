"""Чтение публичных запусков Junkie без обращения к модели и без подстановок."""
from ..adapter import AgentDescription
from ..common import AGENT_EVAL, jsonl, sha256
from ..evidence import cite, evidence_artifact
from ..runtime import ToolError
from .junkie_claims import document_evidence
from .junkie_ref import Sandbox, observe
from .junkie_reference import rules_reference
from .junkie_schema import SCHEMA

PURPOSES = {"query": "parse_query", "choose": "choose", "metadata": "metadata"}
TYPES = {"metadata": "model", "parse_query": "model", "search_documents.rank": "retrieval",
         "search_documents": "tool", "choose": "model", "get_document": "tool"}
VERSIONS = ("git_sha", "prompt_version", "index_version")


def model_span(step, prompts):
    purpose = step["purpose"]
    digest = step.get("prompt_sha256")
    span = {"metadata": {"prompt_sha256": digest}}
    if "input" in step:
        inputs = dict(step["input"])
        # Схема из контракта применима к шаблону, хеш которого записан в самом шаге.
        if purpose == "query" and digest and "filters" in step.get("output", {}):
            template = prompts[purpose]
            if sha256(template.encode()) != digest or not all(key in template for key in SCHEMA):
                raise ValueError("Шаблон разбора расходится с трейсом или схемой фильтров")
            inputs["schema"] = SCHEMA
        if purpose == "choose" and "candidates" in inputs:
            inputs["candidates"] = [{"doc_id": c["doc_id"]} for c in inputs["candidates"]]
        span["input"] = inputs
    if "output" in step:
        span["output"] = step["output"]
    return span


def import_trace(row, session, run):
    """В session передают только поля исходного запроса. Итог не заменяет выдачу инструмента."""
    raw = row["trace"]
    prompts = {p["name"]: p["text"] for p in run["prompts"]}
    spans = {}
    for step in raw.get("model_steps", []):
        name = PURPOSES[step["purpose"]]
        spans[name] = model_span(step, prompts)
    for call in raw["calls"]:
        name = call["name"]
        attempt = {"input": call["arguments"], "status": call["status"],
                   "read_doc_ids": call["read_doc_ids"]}
        if name not in spans:
            spans[name] = {"input": call["arguments"], "metadata": {"attempts": [], "read_doc_ids": []}}
        span = spans[name]
        span["metadata"]["attempts"].append(attempt)
        span["metadata"]["read_doc_ids"].extend(call["read_doc_ids"])
        span["level"] = "ERROR" if call["status"] == "error" else "DEFAULT"
        if call.get("status_message"):
            span["status_message"] = call["status_message"]
    meta = {key: raw.get("metadata", {}).get(key) for key in VERSIONS}
    meta.update(user_id=session["user_id"], now=session["now"], timezone=session["timezone"],
                run_id=run["run_id"], run_git_commit=run["git_commit"])
    return {
        "trace_id": f"{run['run_id']}/{row['id']}", "metadata": meta,
        "session": {"query": session["query"], "context": session["context"]},
        "spans": spans, "parsed_query": row.get("parsed_query"),
        "final": {key: row[key] for key in ("status", "action", "result_doc_ids", "has_more", "error_code") if key in row},
    }


class JunkieLive:
    description = AgentDescription(tuple(TYPES), TYPES, set(PURPOSES.values()),
                                   {"search_documents", "get_document"})
    # Для публичных записей нет проверенного снимка исходных файлов.
    _strict = False
    observe = staticmethod(observe)
    rules_reference = staticmethod(rules_reference)
    target = Sandbox.target
    complete_reference = Sandbox.complete_reference

    def __init__(self, trace):
        self.trace = trace

    def get_trace(self, trace_id):
        if self.trace["trace_id"] != trace_id:
            raise ToolError("not_found")
        return self.trace

    def read_source(self):
        return {d["doc_id"]: d for d in jsonl(AGENT_EVAL / "documents.jsonl")}

    def missing_io(self, trace):
        spans = trace["spans"]
        missing = self.description.missing_io(trace)
        missing.extend(k for k in VERSIONS[1:] if not trace["metadata"].get(k))
        if "parse_query" not in spans:
            missing.append("generation_io")
        if "search_documents" in spans and "search_documents.rank" not in spans:
            missing.append("rank_output")
        return missing + ["replay"]

    def check_version(self, version):
        return False

    def is_deterministic(self, trace):
        return False

    def read_index(self, version):
        raise ToolError("unavailable")

    def estimate_replay(self):
        raise ToolError("unavailable")

    def replay(self, overrides):
        raise ToolError("unavailable")

    def replacement(self, step, trace, source, target, reference):
        raise ToolError("unavailable")

    def correct(self, trace, source, target, reference):
        raise ToolError("unavailable")

    def model_context(self, trace, source):
        raise ToolError("unavailable")

    def accept_reference(self, trace, source, reference, proposal):
        raise ToolError("unavailable")

    def evidence(self, trace, source, index, code_available, complaint, findings, verdicts, failure_type):
        artifact = evidence_artifact(trace, source, index, code_available=False, schema=SCHEMA, complaint=complaint)
        refs = ["session.query"]
        for step, span in trace["spans"].items():
            refs.extend(f"{step}.{field}" for field in ("input", "output") if field in span)
        for finding in findings.values():
            # Дополнительные ссылки стенда, например на сборку промпта, в архиве могут отсутствовать.
            finding["evidence"] = [ref for ref in finding["evidence"] if cite(artifact, ref)]
            refs.extend(finding["evidence"])
            for claim in finding["claims"]:
                if claim["document"]:
                    claim["document_evidence"] = document_evidence(artifact, claim["document"])
        refs = list(dict.fromkeys(refs))
        return refs, [cite(artifact, ref) for ref in refs]
