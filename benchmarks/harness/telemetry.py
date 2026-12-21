"""Поля Langfuse для одного разбора. Тексты остаются у адаптера."""
from threading import Lock
from time import perf_counter

from .adapters.junkie_telemetry import agent_fields
from .common import PROMPTS, json_bytes, sha256
from .runtime import Runtime, capture
from .suite import run_id, safe_analyze as analyze

file_lock = Lock()
MODEL_PROMPT = {"select_hypotheses": "diagnose", "propose_reference": "reference"}
ERRORS = {"timeout", "unavailable", "rate_limit", "invalid_arguments", "not_found", "budget_exhausted",
          "invalid_response", "input_too_large", "replay_failed", "replay_budget_insufficient", "service_error"}


def digest(value):
    return sha256(json_bytes(value))


def error_code(value):
    if value and value not in ERRORS:
        return "other"
    return value


def reference_fields(value):
    ref = value or {}
    return {"basis": ref.get("basis"), "action": ref.get("action"), "doc_ids": ref.get("doc_ids", []),
            "filters": list(ref.get("filters", {})), "rejected": ref.get("rejected", [])}


def findings(items):
    return [{"step": item["step"], "reasons": item["reasons"]} for item in items]


def rate_limit(report):
    return max((max(1, e["retry_after"]) for e in report["events"]
                if e["name"] in Runtime.MODEL_TOOLS and e["error"] == "rate_limit"), default=0)


def rejected_by_api(report):
    calls = [e for e in report["events"] if e["name"] in Runtime.MODEL_TOOLS]
    return bool(calls) and all(e["error"] == "rate_limit" for e in calls)


def record_analysis(path, run, summary, case_id, repeat, trace_id, complaint, adapter, *, wait_for_api=False, **kwargs):
    if not path:
        return analyze(trace_id, complaint, adapter, **kwargs)
    observer = Observation(adapter)
    token = capture.set(observer)
    try:
        report = analyze(trace_id, complaint, observer, **kwargs)
    finally:
        capture.reset(token)
    row = observer.export(report, run, summary, case_id, repeat, complaint)
    if wait_for_api and rejected_by_api(report):
        path = path.with_name("api-pauses.jsonl")
    data = json_bytes(row) + b"\n"
    with file_lock, path.open("ab") as stream:
        stream.write(data)
    return report


class Observation:
    """Адаптер выполняет проверки. Сохраняем их входы и выходы до следующего шага."""

    def __init__(self, adapter):
        self.adapter = adapter
        self.spans = []
        self.agents = []
        self.remaining = {}
        self.missing = []
        self.started = self.timestamp = None

    def __getattr__(self, name):
        return getattr(self.adapter, name)

    def add(self, name, start, inputs, outputs, reads, writes, duration=None, **extra):
        self.spans.append({
            "name": name, "start_ms": (start - self.started) * 1000,
            "duration_ms": duration if duration is not None else (perf_counter() - start) * 1000,
            "input": inputs, "output": outputs,
            "read": reads, "written": writes, "remaining": self.remaining, **extra})

    def missing_io(self, trace):
        self.missing = self.adapter.missing_io(trace)
        return self.missing

    def observe(self, trace, source, index, complaint, **kwargs):
        start = perf_counter()
        result = self.adapter.observe(trace, source, index, complaint, **kwargs)
        if len(self.agents) == 1:
            name = "rules" if not kwargs.get("reference") else "rules_with_reference"
            self.add(name, start, {"advanced": kwargs["advanced"], "code_available": kwargs["code_available"]},
                     {"findings": findings(result.values()), "missing": self.missing},
                     ["trace", "source", "index", "complaint"], ["findings"])
        return result

    def rules_reference(self, trace, source, complaint):
        start = perf_counter()
        result = self.adapter.rules_reference(trace, source, complaint)
        self.add("rules_reference", start, {"trace_id": trace["trace_id"]}, reference_fields(result),
                 ["trace", "source", "complaint"], ["reference"])
        return result

    def accept_reference(self, trace, source, reference, proposal):
        start = perf_counter()
        accepted, rejected = self.adapter.accept_reference(trace, source, reference, proposal)
        self.add("check_reference", start, reference_fields(proposal),
                 dict(reference_fields(accepted), rejected=rejected), ["proposal", "source"], ["reference"])
        return accepted, rejected

    def complete_reference(self, reference):
        start = perf_counter()
        complete = self.adapter.complete_reference(reference)
        self.add("complete_reference", start, reference_fields(reference), {"complete": complete},
                 ["reference"], ["reference_complete"])
        return complete

    def correct(self, trace, source, target, reference):
        start = perf_counter()
        correct = self.adapter.correct(trace, source, target, reference)
        # Результаты повторов уже записаны в спанах replay.
        if len(self.agents) == 1:
            self.add("check_result", start, {"trace_id": trace["trace_id"]}, {"correct": correct},
                     ["trace", "source", "reference"], ["result_correct"])
        return correct

    def evidence(self, *args, **kwargs):
        self.report_start = perf_counter()
        return self.adapter.evidence(*args, **kwargs)

    def tool(self, rt, start, event, args, result):
        limit = rt.limits
        self.remaining = {"steps": limit.steps - len(rt.events), "replays": limit.replays - rt.replays,
                          "seconds": max(0, limit.seconds - (perf_counter() - rt.started)),
                          "usd": max(0, limit.usd - rt.cost)}
        name = event["name"]
        code = error_code(event["error"])
        if code:
            result = None
        inputs, outputs = {}, {}
        reads, writes = [], []
        if name in {"get_trace", "replay"}:
            if name == "get_trace":
                inputs, reads, writes = {"trace_id": args[0]}, ["trace_id"], ["trace"]
            else:
                inputs = {"substitutions": list(args[0]), "overrides_sha256": digest(args[0])}
                reads, writes = ["trace", "overrides"], ["replay_runs"]
            if result is not None:
                self.agents.append(result)
                outputs = {"trace_id": result["trace_id"], "steps": list(result["spans"])}
        elif name in {"read_index", "read_source"}:
            reads = ["index_version"] if args else ["trace"]
            writes = ["index" if args else "source"]
            inputs = {"version": args[0]} if args else {}
            outputs = {"available": result is not None, "doc_ids": list(result or {})}
            if code:
                self.missing.append("index_snapshot" if args else "source_access")
        elif name == "check_version":
            inputs, outputs = {"git_sha": args[0]}, {"available": result}
            reads, writes = ["git_sha"], ["code_available"]
            if not result:
                self.missing.append("git_sha")
        elif name in Runtime.MODEL_TOOLS:
            inputs = {"request_sha256": event.get("request_sha256"), "complaint_sha256": digest(args[1])}
            if name == "select_hypotheses":
                inputs["candidates"] = findings(args[0])
                outputs = {"steps": (result or {}).get("steps", [])}
                reads, writes = ["findings", "complaint"], ["selected"]
            else:
                inputs.update(query_sha256=digest(args[0]["query"]), catalog_ids=event.get("catalog_ids", []))
                outputs = reference_fields((result or {}).get("reference"))
                reads, writes = ["trace", "source", "complaint"], ["proposal"]
        self.add(name, start, inputs, outputs, reads, [] if code else writes, event["duration_ms"],
                 error=code, accepted=not code, cost_usd=event["cost_usd"], cost_kind=event.get("cost_kind"),
                 input_tokens=event["input_tokens"],
                 output_tokens=event["output_tokens"], attempt=rt.calls[name])

    def export(self, report, run, summary, case_id, repeat, complaint):
        events = report["events"]
        replay = {r["trace_id"]: r for r in report["replay_runs"]}
        for span in self.spans:
            if span["name"] == "replay":
                span["output"].update(replay.get(span["output"].get("trace_id"), {}))
            if span["name"] in MODEL_PROMPT:
                prompt = MODEL_PROMPT[span["name"]]
                span.update(model=summary["diagnosis_model"], prompt=prompt,
                            prompt_sha256=summary.get("prompts", PROMPTS)[prompt]["sha256"])
        intake = self.intake_ms
        output = {key: report[key] for key in ("root_step", "failure_type", "status", "termination", "secondary")}
        inputs = {"findings": findings(report["findings"]), "missing": report["missing"],
                  "citations": [{"pointer": c["pointer"], "sha256": c["value_sha256"]} for c in report["citations"]]}
        end = self.started + report["duration_ms"] / 1000
        if report["termination"] == "service_error":
            # Падение диагноста: отдельный спан с уровнем ERROR, чтобы отказ был виден в трейсе разбора.
            problem = next(p for p in report["problems"] if p.get("error") == "service_error")
            after = self.spans[-1]["name"] if self.spans else None
            self.add("diagnosis_error", end, {"after": after},
                     {"exception": problem["exception"], "where": problem.get("where")},
                     [], [], duration=0.0, error="service_error")
        start = getattr(self, "report_start", end)
        self.add("report", start, inputs, output, ["findings", "reference", "replay_runs"],
                 ["report"], duration=(end - start) * 1000)
        meta = {k: report[k] for k in ("analysis_id", "trace_id", "mode", "duration_ms", "cost_usd",
                                       "replay_count", "limits", "termination", "status")}
        calls = sum(e["name"] in Runtime.MODEL_TOOLS for e in events)
        reserve = sum(e["cost_usd"] for e in events if e.get("cost_kind") == "reserved_upper_bound")
        meta.update(case_id=case_id, repeat=repeat, intake_ms=intake, steps=len(events),
                    model_calls=calls, reserved_usd=reserve, usage_usd=report["cost_usd"] - reserve,
                    tool_errors=sum(e["status"] == "error" for e in events),
                    rule=(report["replay_plan"] or {}).get("rule"),
                    execution="replay" if summary["model_kind"] == "recorded" else "live",
                    code_sha256=summary["code_sha256"], taxonomy_sha256=summary["taxonomy_sha256"],
                    model=summary["diagnosis_model"] if calls else None,
                    model_parameters=summary["model_parameters"] if calls else None)
        return {"analysis_id": report["analysis_id"], "trace_id": report["trace_id"],
                "name": run_id(run), "timestamp": self.timestamp, "metadata": meta,
                "input": {"complaint_sha256": digest(complaint), "trace_id": report["trace_id"]},
                "output": output, "spans": self.spans, "agents": [agent_fields(t) for t in self.agents]}
