from dataclasses import asdict
from time import perf_counter

from .adapter import AgentAdapter
from ..common import json_bytes, sha256
from .runtime import Limits, Runtime, ToolError


def check_repeat(original, row, runs, overrides, same_version, deterministic=False, suspects=()):
    key = row.get("trace_id")
    if not isinstance(key, str) or not key or key == original["trace_id"] or any(r["trace_id"] == key for r in runs):
        raise ToolError("repeated_trace_id")
    before, after = original["metadata"], row.get("metadata", {})
    left, right = before.get("git_sha"), after.get("git_sha")
    if left != right and not (right and same_version and same_version(left, right)):
        raise ToolError("version_changed")
    keys = ("config_hash", "index_version", "session_id", "user_id", "now", "timezone")
    if any(before.get(k) != after.get(k) for k in keys) or original.get("session") != row.get("session"):
        raise ToolError("environment_changed")
    for name, value in overrides.items():
        if json_bytes(row["spans"].get(name, {}).get("output")) != json_bytes(value):
            raise ToolError("override_not_applied")
    if deterministic:
        if not overrides:
            for name in suspects:
                old, new = (t["spans"].get(name, {}).get("output") for t in (original, row))
                if json_bytes(old) != json_bytes(new):
                    raise ToolError("baseline_mismatch")
            if json_bytes(original["final"]) != json_bytes(row["final"]):
                raise ToolError("baseline_mismatch")
        changed = sha256(json_bytes(overrides))
        final = sha256(json_bytes(row["final"]))
        if any(r["overrides_sha256"] == changed and r["final_sha256"] != final for r in runs):
            raise ToolError("unstable_replay")


def analyze(trace_id, complaint, sandbox: AgentAdapter, *, mode="service", limits=None, model=None, reference_matches=None,
            analysis_id=None, inputs=None):
    rt = Runtime(limits or Limits())
    if analysis_id:
        rt.analysis_id = analysis_id
    if model:
        model = model.for_analysis(rt.analysis_id)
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
    replay_plan = None
    estimate = None
    partial = False

    def run_tool(name, fn, *args):
        try:
            return rt.call(name, fn, *args)
        except ToolError as exc:
            problems.append({"tool": name, "error": exc.code})
            if exc.code == "budget_exhausted":
                raise
            return None

    def secondary_causes(names):
        return [{"step": name, "failure_type": types[name], "necessity": "unchecked"} for name in names]

    def replay(overrides, required, *, phase="confirmation", omitted=None):
        def validate(row):
            check_repeat(trace, row, replay_runs, overrides, sandbox.description.same_version,
                         deterministic and phase == "confirmation", candidates)

        for _ in range(2):
            try:
                rt.check()
                if rt.replays >= replay_plan["attempts"] or not rt.fits_replays(1, estimate):
                    raise ToolError("replay_budget_insufficient")
                row = rt.call("replay", sandbox.replay, overrides, reserve=estimate.usd, validate=validate)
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
                if exc.code in {"budget_exhausted", "replay_budget_insufficient"}:
                    raise
                if exc.code not in {"timeout", "unavailable"}:
                    raise ToolError("replay_failed") from exc
        raise ToolError("replay_failed")

    try:
        trace = run_tool("get_trace", sandbox.get_trace, trace_id)
        if trace is not None and trace.get("trace_id") != trace_id:
            raise ValueError("Получен трейс другого запуска")
        if trace is None:
            missing.append("trace")
        else:
            missing.extend(sandbox.missing_io(trace))
            version = trace["metadata"].get("git_sha")
            code_available = bool(version and run_tool("check_version", sandbox.check_version, version))
            if not code_available:
                missing.append("git_sha")
            source = run_tool("read_source", sandbox.read_source)
            if source is None:
                missing.append("source_access")
            index = run_tool("read_index", sandbox.read_index, trace["metadata"].get("index_version"))
            if index is None:
                missing.append("index_snapshot")
            findings = sandbox.observe(trace, source, index, complaint, advanced=mode != "baseline", code_available=code_available)
            if source is not None:
                reference = sandbox.rules_reference(trace, source, complaint)
            if (mode != "baseline" and model and sandbox.description.reference and not findings and not missing
                    and source is not None and not (reference or {}).get("complete")):
                # Правила не нашли нарушений: модель предлагает эталон итога, код проверяет его по источнику.
                context = sandbox.model_context(trace, source)
                try:
                    result = rt.call("propose_reference", model.propose_reference, context, complaint,
                                     sandbox.description.reference, reserve=model.reserve)
                    if result["error"]:
                        problems.append({"tool": "propose_reference", "error": result["error"]})
                    proposed, rejected = sandbox.accept_reference(trace, source, reference, result["reference"])
                    if proposed:
                        reference = {**proposed, "basis": "model"}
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
                secondary = secondary_causes(selected[1:])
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
                        if exc.code == "rate_limit":
                            break
                        if exc.code == "budget_exhausted":
                            raise
                if proposal:
                    selected = list(dict.fromkeys(proposal + selected))[:rt.limits.hypotheses]
                    root, failure_type = selected[0], types[selected[0]]
                    secondary = secondary_causes(selected[1:])
            # «Сбой не найден» только при полном эталоне итога: файл из жалобы или проверенное предложение модели.
            # Явные ограничения запроса проверяют итог лишь частично (не видят историю), поэтому их мало (К3, К4).
            if (not missing and not findings and reference
                    and sandbox.complete_reference(reference)
                    and sandbox.correct(trace, source, required, reference)):
                status, failure_type = "probable", "none"
            if mode in {"service", "known"} and selected and not missing:
                deterministic = sandbox.is_deterministic(trace)
                rule = sandbox.description.confirmation_rule(deterministic)
                n, high, low = rule.n, rule.high, rule.low
                basis = trace
                overrides = {}
                originals = None
                # Поздняя подстановка может скрыть более ранний сбой в том же трейсе.
                candidates = sorted(selected, key=steps.index)
                estimate = sandbox.estimate_replay()
                count = len(candidates)
                while count and not rt.fits_replays(n * (1 + count), estimate):
                    count -= 1
                planned = n * (1 + count) if count else 0
                planned_checks = 0
                if count > 1:
                    while planned_checks < count and rt.fits_replays(planned + n, estimate):
                        planned_checks += 1
                        planned += n
                # На каждый вызов разрешён один ретрай, общий резерв ограничен всеми лимитами.
                attempts = planned
                while attempts < 2 * planned and rt.fits_replays(attempts + 1, estimate):
                    attempts += 1
                replay_plan = {"series_size": n, "rule": asdict(rule), "per_attempt": asdict(estimate),
                               "candidates": candidates[:count], "deferred_candidates": candidates[count:],
                               "necessity_series": planned_checks, "nominal_attempts": planned,
                               "retry_reserve": attempts - planned, "attempts": attempts,
                               "usd": attempts * estimate.usd, "seconds": attempts * estimate.seconds}
                if not count:
                    raise ToolError("replay_budget_insufficient")
                for step in candidates[:count]:
                    value = sandbox.replacement(step, basis, source, required, reference)
                    if value is None or value == basis["spans"].get(step, {}).get("output"):
                        break
                    if not rt.fits_replays(2 * n if originals is None else n, estimate):
                        raise ToolError("replay_budget_insufficient")
                    if originals is None:
                        for _ in range(n):
                            replay({}, required)
                        originals = replay_runs.copy()
                    candidate_root = next(iter(overrides), step)
                    bad_root = sum(candidate_root in row["failed_steps"] for row in originals)
                    bad_final = sum(not row["correct"] for row in originals)
                    overrides[step] = value
                    test = {"steps": list(overrides), "overrides": dict(overrides), "n": n, "high": high, "low": low,
                            "root_failures": bad_root, "wrong_before": bad_final, "wrong_after": 0, "completed": 0}
                    tests.append(test)
                    if sum(candidate_root in row["failed_steps"] and not row["correct"] for row in originals) < high:
                        break
                    if not rt.fits_replays(n, estimate):
                        raise ToolError("replay_budget_insufficient")
                    for _ in range(n):
                        repaired = replay(overrides, required)
                        correct = replay_runs[-1]["correct"]
                        test["wrong_after"] += not correct
                        test["completed"] += 1
                        if not correct:
                            basis = repaired
                    if test["wrong_after"] <= low:
                        original_passed = (reference_matches(trace) if reference_matches
                                           else sandbox.correct(trace, source, required, reference))
                        if original_passed:
                            raise ToolError("original_passed")
                        root, failure_type, status = candidate_root, types[candidate_root], "confirmed"
                        secondary = []
                        if len(overrides) > 1:
                            checks = test["necessity_checks"] = []
                            for omitted in overrides:
                                remaining = {k: v for k, v in overrides.items() if k != omitted}
                                check = {"step": omitted, "necessity": "unchecked", "completed": 0,
                                         "wrong": 0, "overrides_sha256": sha256(json_bytes(remaining))}
                                checks.append(check)
                                if rt.stop or rt.replays + n > attempts or not rt.fits_replays(n, estimate):
                                    check["reason"] = rt.stop or "replay_budget_insufficient"
                                    continue
                                try:
                                    for _ in range(n):
                                        row = replay(remaining, required, phase="necessity", omitted=omitted)
                                        replay_runs[-1]["masked_by"] = sandbox.description.masked_by(
                                            omitted, row, overrides[omitted], remaining)
                                        check["wrong"] += not replay_runs[-1]["correct"]
                                        check["completed"] += 1
                                except ToolError as exc:
                                    check["reason"] = rt.stop or exc.code
                                    problems.append({"tool": "necessity", "error": exc.code})
                                    continue
                                if check["wrong"] <= low:
                                    masked = any(r["masked_by"] for r in replay_runs[-n:])
                                    check["necessity"] = "masked" if masked else "not_needed"
                                elif check["wrong"] >= high:
                                    check["necessity"] = "needed"
                                else:
                                    check["necessity"] = "inconclusive"
                            root_check = checks[0]["necessity"]
                            if root_check != "needed":
                                status = "probable"
                                problems.append({"tool": "necessity", "error": "root_" + root_check})
                            secondary = [{"step": c["step"], "failure_type": types[c["step"]],
                                          "necessity": c["necessity"]}
                                         for c in checks[1:] if c["necessity"] != "not_needed"]
                            if rt.stop:
                                status = "probable"
                        if reference and reference.get("basis") == "model":
                            # Эталон модели задаёт и сбой, и исправление: повтор не проверяет его релевантность.
                            status = "probable"
                            problems.append({"tool": "analysis", "error": "model_reference_not_confirmable"})
                        break
                else:
                    partial = count < len(candidates)
    except ToolError as exc:
        partial = exc.code == "replay_budget_insufficient"
        if exc.code != "budget_exhausted":
            problems.append({"tool": "analysis", "error": exc.code})
        if status == "confirmed":
            status = "probable" if root else "unresolved"

    if inputs is not None:
        inputs.update(trace=trace, source_manifest=source, index_snapshot=index, request={"complaint": complaint})
    evidence, citations = [], []
    if trace:
        evidence, citations = sandbox.evidence(trace, source, index, code_available, complaint,
                                              findings, verdicts, failure_type)
    events = [event for event in rt.events if event["name"] == "replay"]
    replay_actual = {"attempts": len(events), "usd": sum(e["cost_usd"] for e in events),
                     "seconds": sum(e["duration_ms"] for e in events) / 1000}
    return {
        "replay_plan": replay_plan, "replay_actual": replay_actual,
        "analysis_id": rt.analysis_id, "trace_id": trace_id, "mode": mode,
        "status": status, "failure_type": failure_type, "root_step": root, "secondary": secondary,
        "failure_types": types, "step_verdicts": verdicts, "findings": [findings[name] for name in steps if name in findings],
        "evidence": evidence, "citations": citations, "missing": sorted(set(missing)), "problems": problems,
        "reference": reference and dict(reference, rejected=rejected),
        "replay": tests, "replay_runs": replay_runs,
        "termination": rt.stop or ("replay_budget_insufficient" if partial else "insufficient_data" if missing else
                                   "replay_failed" if any(problem["error"] == "replay_failed" for problem in problems)
                                   else "completed"),
        "duration_ms": (perf_counter() - rt.started) * 1000, "cost_usd": rt.cost, "events": rt.events,
        "replay_count": rt.replays, "limits": asdict(rt.limits),
    }
