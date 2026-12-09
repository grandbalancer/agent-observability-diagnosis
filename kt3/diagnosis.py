from dataclasses import asdict
from time import perf_counter

from .adapter import AgentAdapter
from .common import json_bytes, sha256
from .runtime import Limits, Runtime, ToolError


def analyze(trace_id, complaint, sandbox: AgentAdapter, *, mode="service", limits=None, model=None, reference_matches=None):
    rt = Runtime(limits or Limits())
    steps = sandbox.description.steps
    types = sandbox.description.failure_types
    findings = {}
    trace, source, index = None, None, None
    missing, problems, tests, replay_runs = [], [], [], []
    code_available = False
    verdicts = {name: "unverified" for name in steps}
    status, failure_type, root, secondary = "unresolved", None, None, []
    selected = []
    reference, rejected = None, []

    def run_tool(name, fn, *args):
        try:
            return rt.call(name, fn, *args)
        except ToolError as exc:
            problems.append({"tool": name, "error": exc.code})
            if exc.code == "budget_exhausted":
                raise
            return None

    def replay(overrides, required, *, phase="confirmation", omitted=None):
        for _ in range(2):
            try:
                row = rt.call("replay", sandbox.replay, overrides)
                failed = sandbox.observe(row, source, index, complaint, advanced=True, code_available=code_available,
                                 reference=reference)
                correct = (reference_matches(row) if reference_matches
                           else sandbox.correct(row, source, required, reference))
                replay_runs.append({
                    "trace_id": row["trace_id"], "substitutions": list(overrides),
                    "phase": phase, "omitted": omitted,
                    "overrides_sha256": sha256(json_bytes(overrides)),
                    "final_sha256": sha256(json_bytes(row["final"])),
                    "failed_steps": sorted(failed, key=steps.index), "correct": correct,
                })
                return row
            except ToolError as exc:
                problems.append({"tool": "replay", "error": exc.code})
                if exc.code in {"budget_exhausted", "invalid_arguments"}:
                    raise
        raise ToolError("replay_failed")

    try:
        trace = run_tool("get_trace", sandbox.get_trace, trace_id)
        if trace is None:
            missing.append("trace")
        else:
            missing.extend(sandbox.missing_io(trace))
            version = trace["metadata"].get("git_sha")
            code_available = bool(version and run_tool("check_version", sandbox.check_version, version))
            if version and not code_available:
                missing.append("git_sha")
            source = run_tool("read_source", sandbox.read_source)
            if source is None:
                missing.append("source_access")
            index = run_tool("read_index", sandbox.read_index, trace["metadata"]["index_version"])
            if index is None:
                missing.append("index_snapshot")
            findings = sandbox.observe(trace, source, index, complaint, advanced=mode != "baseline", code_available=code_available)
            if source is not None:
                reference = sandbox.rules_reference(trace, source, complaint)
            if mode != "baseline" and model and not findings and not missing and source is not None:
                # Правила не нашли нарушений: модель предлагает эталон итога, код проверяет его по источнику.
                context = sandbox.model_context(trace, source)
                try:
                    result = rt.call("propose_reference", model.propose_reference, context, complaint,
                                     reserve=model.reserve)
                    if result["error"]:
                        problems.append({"tool": "propose_reference", "error": result["error"]})
                    proposed, rejected = sandbox.accept_reference(trace, source, reference, result["reference"])
                    if proposed:
                        reference = proposed
                        findings = sandbox.observe(trace, source, index, complaint, advanced=True,
                                           code_available=code_available, reference=reference)
                except ToolError as exc:
                    problems.append({"tool": "propose_reference", "error": exc.code})
                    if exc.code == "budget_exhausted":
                        raise
            required = sandbox.target(trace, source, complaint, reference) if source is not None else None
            verdicts = {name: ("fail" if name in findings else "absent" if name not in trace["spans"] and
                              "required_spans" not in missing else "ok" if "output" in trace["spans"].get(name, {})
                              else "unverified") for name in steps}
            selected = sorted(findings, key=steps.index)[:rt.limits.hypotheses]
            if mode == "baseline" and missing:
                selected = []
            if selected:
                root = selected[0]
                failure_type, status = types[root], "probable"
                secondary = [{"step": step, "failure_type": types[step]} for step in selected[1:]]
            if mode != "baseline" and model and selected:
                candidates = [{"step": step, "reasons": findings[step]["reasons"]} for step in selected]
                proposal = None
                for _ in range(2):
                    try:
                        result = rt.call("select_hypotheses", model.choose, candidates, complaint, reserve=model.reserve)
                        if result["error"]:
                            problems.append({"tool": "select_hypotheses", "error": result["error"]})
                        else:
                            proposal = result["steps"]
                            break
                    except ToolError as exc:
                        problems.append({"tool": "select_hypotheses", "error": exc.code})
                        if exc.code == "budget_exhausted":
                            raise
                if proposal:
                    selected = list(dict.fromkeys(proposal + selected))[:rt.limits.hypotheses]
                    root, failure_type = selected[0], types[selected[0]]
                    secondary = [{"step": step, "failure_type": types[step]} for step in selected[1:]]
            # «Сбой не найден» только при полном эталоне итога: файл из жалобы или проверенное предложение модели.
            # Явные ограничения запроса проверяют итог лишь частично (не видят историю), поэтому их мало (К3, К4).
            if (not missing and not findings and reference
                    and sandbox.complete_reference(reference)
                    and sandbox.correct(trace, source, required, reference)):
                status, failure_type = "probable", "none"
            if mode in {"service", "known"} and selected and not missing:
                n, high, low = (3, 3, 0) if sandbox.is_deterministic(trace) else (5, 4, 1)
                basis = trace
                overrides = {}
                originals = None
                # Поздняя подстановка может скрыть более ранний сбой в том же трейсе.
                for step in sorted(selected, key=steps.index):
                    value = sandbox.replacement(step, basis, source, required, reference)
                    if value is None or value == basis["spans"].get(step, {}).get("output"):
                        break
                    if originals is None:
                        for _ in range(n):
                            replay({}, required)
                        originals = replay_runs.copy()
                    candidate_root = next(iter(overrides), step)
                    bad_root = sum(candidate_root in row["failed_steps"] for row in originals)
                    bad_final = sum(not row["correct"] for row in originals)
                    overrides[step] = value
                    test = {"steps": list(overrides), "overrides": dict(overrides), "n": n,
                            "root_failures": bad_root, "wrong_before": bad_final, "wrong_after": 0, "completed": 0}
                    tests.append(test)
                    if sum(candidate_root in row["failed_steps"] and not row["correct"] for row in originals) < high:
                        break
                    for _ in range(n):
                        repaired = replay(overrides, required)
                        correct = replay_runs[-1]["correct"]
                        test["wrong_after"] += not correct
                        test["completed"] += 1
                        if not correct:
                            basis = repaired
                    if test["wrong_after"] <= low:
                        root, failure_type, status = candidate_root, types[candidate_root], "confirmed"
                        secondary = [{"step": name, "failure_type": types[name]} for name in list(overrides)[1:]]
                        if len(overrides) > 1:
                            checks = test["necessity_checks"] = []
                            for omitted in overrides:
                                remaining = {k: v for k, v in overrides.items() if k != omitted}
                                check = {"step": omitted, "necessity": "unchecked", "completed": 0,
                                         "wrong": 0, "overrides_sha256": sha256(json_bytes(remaining))}
                                checks.append(check)
                                if (rt.replays + n > rt.limits.replays
                                        or len(rt.events) + n > rt.limits.steps):
                                    continue
                                for _ in range(n):
                                    replay(remaining, required, phase="necessity", omitted=omitted)
                                    check["wrong"] += not replay_runs[-1]["correct"]
                                    check["completed"] += 1
                                if check["wrong"] <= low:
                                    check["necessity"] = "not_needed"
                                elif check["wrong"] >= high:
                                    check["necessity"] = "needed"
                                else:
                                    check["necessity"] = "inconclusive"
                            secondary = [{"step": c["step"], "failure_type": types[c["step"]]}
                                         for c in checks if c["step"] != root and c["necessity"] == "needed"]
                        if reference and reference["basis"] == "model":
                            # Эталон модели задаёт и сбой, и исправление: повтор не проверяет его релевантность.
                            status = "probable"
                            problems.append({"tool": "analysis", "error": "model_reference_not_confirmable"})
                        break
    except ToolError as exc:
        if exc.code != "budget_exhausted":
            problems.append({"tool": "analysis", "error": exc.code})
        if status == "confirmed":
            status = "probable" if root else "unresolved"

    evidence, citations = [], []
    if trace:
        evidence, citations = sandbox.evidence(trace, source, index, code_available, complaint,
                                              findings, verdicts, failure_type)
    return {
        "analysis_id": rt.analysis_id, "trace_id": trace_id, "mode": mode,
        "status": status, "failure_type": failure_type, "root_step": root, "secondary": secondary,
        "step_verdicts": verdicts, "findings": [findings[name] for name in steps if name in findings],
        "evidence": evidence, "citations": citations, "missing": sorted(set(missing)), "problems": problems,
        "reference": reference and dict(reference, rejected=rejected),
        "replay": tests, "replay_runs": replay_runs,
        "termination": rt.stop or ("insufficient_data" if missing else
                                   "replay_failed" if any(problem["error"] == "replay_failed" for problem in problems)
                                   else "completed"),
        "duration_ms": (perf_counter() - rt.started) * 1000, "cost_usd": rt.cost, "events": rt.events,
        "replay_count": rt.replays, "limits": asdict(rt.limits),
    }
