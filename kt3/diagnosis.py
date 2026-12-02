from dataclasses import asdict
from time import perf_counter

from .common import (AGENT_MODEL, PROMPTS, SCHEMA, STEPS, TYPES, bounded_history,
                     json_bytes, normalized_root, sha256)
from .claims import document_evidence, make_claims
from .corpus import matches
from .evidence import cite, evidence_artifact
from .reference import (eligible_documents, explicit_order, final_is_valid, named_document, owner_catalog,
                        parse_action, replacement, required_results, rules_reference, stated_filters, verify_reference)
from .runtime import Limits, Runtime, ToolError, missing_io


# Коды наблюдений и ссылки формируются по фактическим полям, поломки оценщика закрыты.
def observe(trace, source, index, complaint, *, advanced, code_available=True, reference=None):
    spans = trace["spans"]
    tool = spans.get("search_documents", {})
    rank = spans.get("search_documents.rank", {})
    tool_out = tool.get("output", {})
    rank_out = rank.get("output", {})
    metadata = rank.get("metadata", {})
    index_version = metadata.get("index_version")
    results = tool_out.get("results", [])
    user = trace["metadata"]["user_id"]
    own = {i: d for i, d in (source or {}).items() if d["owner_id"] == user}
    findings = {}

    def add(step, code, *refs, expected=None):
        finding = findings.setdefault(step, {"step": step, "reasons": [], "evidence": [], "claims": []})
        claims = make_claims(step, code, refs, expected)
        if code not in finding["reasons"]:
            finding["reasons"].append(code)
        finding["claims"].extend(c for c in claims if c not in finding["claims"])
        proof_refs = [ref for claim in claims for ref in claim["refs"]]
        finding["evidence"] = list(dict.fromkeys(finding["evidence"] + list(refs) + proof_refs))

    build = spans.get("build_parse_prompt", {})
    parse_step = spans.get("parse_query", {})
    parsed = parse_step.get("output")
    if "output" in build:
        output = build["output"]
        if ((not output.get("now") and trace["metadata"].get("now"))
                or len(output.get("context", [])) != len(bounded_history(trace["session"]["context"]))):
            add("build_parse_prompt", "lost_time_or_history",
                "build_parse_prompt.output", "trace.metadata.now", "session.context")
        if advanced:
            if output.get("context") != bounded_history(trace["session"]["context"]):
                add("build_parse_prompt", "changed_context", "build_parse_prompt.output", "session.context")
            if code_available and (output.get("template") != PROMPTS["parse"]["text"]
                    or build["metadata"].get("prompt_version") != PROMPTS["parse"]["sha256"]):
                add("build_parse_prompt", "template_revision", "build_parse_prompt.metadata.prompt_version",
                    "build_parse_prompt.output", "git:prompts/parse.md")
            if code_available and output.get("schema") != SCHEMA:
                add("build_parse_prompt", "changed_schema", "build_parse_prompt.output", "git:schema")

    if advanced and parsed and parse_step.get("input") and "build_parse_prompt" not in findings:
        schema = parse_step["input"].get("schema", [])
        query = parse_step["input"]["query"]
        requested = stated_filters(query, parse_step["input"].get("now"))
        if explicit_order(query) and parsed.get("order_by") != explicit_order(query):
            add("parse_query", "explicit_order_missing", "parse_query.input.query", "parse_query.output.order_by")
        if any(key in schema and parsed["filters"].get(key) != value for key, value in requested.items()):
            add("parse_query", "explicit_filter_missing", "parse_query.input.query",
                "parse_query.output.filters", "build_parse_prompt.output")

    if rank.get("level") == "ERROR":
        add("search_documents.rank", "rank_error", "search_documents.rank.level")
    if tool.get("level") == "ERROR":
        add("search_documents", "tool_error", "search_documents.level", "search_documents.status_message")
    tool_input = tool.get("input", {})
    filters = tool_input.get("filters", {})
    if tool_out:
        count = rank_out.get("count")
        if any(not row.get("source") for row in results) or len(results) > 5:
            add("search_documents", "invalid_tool_results", "search_documents.output.results")
        if len({d["doc_id"] for d in results}) < len(results):
            add("search_documents", "duplicate_tool_results", "search_documents.output.results")
        if (count is not None and tool_out["status"] == "ok" and tool_out["has_more"] != (count > 5)):
            add("search_documents", "overflow_mismatch", "search_documents.output.has_more",
                "search_documents.rank.output.count", f"source:owner={user}")
        if source is not None:
            for doc_id in tool["metadata"]["read_doc_ids"]:
                if doc_id not in own:
                    add("search_documents", "foreign_document_read", "search_documents.metadata.read_doc_ids",
                        f"source:{doc_id}.owner_id")
            for row in results:
                doc_id = row["doc_id"]
                if doc_id not in own or not matches(own[doc_id], filters):
                    refs = ["search_documents.input", "search_documents.output.results", f"source:{doc_id}"]
                    if "format" in filters:
                        refs.append("source:format")
                    add("search_documents", "filters_or_owner_mismatch", *refs)
        if advanced and rank.get("input"):
            db = tool["metadata"]["db"]["query"]
            if db["level"] == "ERROR" and tool_out["status"] == "ok":
                add("search_documents", "masked_db_error", "search_documents.db.query.level",
                    "search_documents.latency", "search_documents.output.results")
            attempts = tool["metadata"]["attempts"]
            if attempts[0]["status"] == "error" and attempts[0]["status_message"] == "invalid_arguments":
                add("search_documents", "invalid_arguments_retry", "search_documents[1].status_message",
                    "search_documents[2].input")
            if any(db["input"].get(key) != tool_input.get(key) for key in ("query", "filters")):
                refs = ["search_documents.input", "search_documents.db.query.input",
                        "search_documents.output.results"]
                if "uploaded_at" in filters and filters["uploaded_at"].get("gte"):
                    refs.append("index:uploaded_at=" + filters["uploaded_at"]["gte"])
                add("search_documents", "changed_tool_arguments", *refs)

        can_rank = (tool_out.get("status") == "ok" and rank_out and "search_documents" not in findings)
        if can_rank and source is not None:
            eligible = eligible_documents(trace, source, filters)
            current = rank_out.get("doc_ids", [])
            required = named_document(trace["session"]["query"], complaint, eligible)
            if advanced:
                missing_from_index = [
                    doc_id for doc_id, doc in eligible.items()
                    if index is not None and (doc_id not in index or any(
                        (index[doc_id].get(field) or []) != (doc.get(field) or [])
                        for field in ("searchable", "content_events", "uploaded_at")
                    ))
                ]
                missing = [required] if required and required not in current else []
                if not tool_input.get("query") and not tool_input.get("selected_ids") and filters and not results:
                    missing.extend(doc_id for doc_id in missing_from_index if doc_id not in current)
                if missing:
                    refs = ["search_documents.output.results", "search_documents.rank.output.doc_ids"]
                    for doc_id in list(dict.fromkeys(missing))[:5]:
                        refs.append(f"source:{doc_id}")
                        if index is not None:
                            refs.append(f"index:{doc_id}")
                    if index is not None and index_version:
                        refs.append(f"index:{index_version}")
                    add("search_documents.rank", "source_candidates_missing", *refs)
            elif required and required not in current:
                if named_document("", complaint, eligible) == required:
                    add("search_documents.rank", "named_document_missing",
                        "search_documents.output.results", f"source:{required}")

    answer = spans.get("build_answer_prompt", {})
    out = answer.get("output", {})
    if out and tool_out:
        data = out.get("data", {})
        if len(data.get("results", [])) != len(results):
            add("build_answer_prompt", "results_lost", "search_documents.output.results", "build_answer_prompt.output")
        if advanced:
            if data.get("results") != results or data.get("error") != tool_out.get("error"):
                add("build_answer_prompt", "result_payload_changed",
                    "search_documents.output.results", "build_answer_prompt.output")
            if data.get("has_more") != tool_out.get("has_more"):
                add("build_answer_prompt", "lost_overflow",
                    "search_documents.output.has_more", "build_answer_prompt.output")
            if code_available and out.get("system") != PROMPTS["answer"]["text"]:
                refs = ["build_answer_prompt.output"]
                refs.extend(f"search_documents.output.results[{d['doc_id']}].snippet" for d in results)
                add("build_answer_prompt", "untrusted_data_in_system_prompt", *refs)

    generation = spans.get("compose_answer", {})
    actual = generation.get("output")
    actual_input = generation.get("input")
    if actual and actual_input:
        supplied = (actual_input.get("prompt") or {}).get("data", {})
        known = {row["doc_id"] for row in supplied.get("results", [])}
        actual_ids = {row["doc_id"] for row in actual["results"]}
        if actual_ids - known or (supplied.get("has_more") and not actual["has_more"]):
            add("compose_answer", "unexpected_ids_or_overflow", "build_answer_prompt.output", "compose_answer.output")
        if advanced and actual_input["action"] == "search" and (
            actual["results"] != supplied.get("results", [])
            or actual["has_more"] != supplied.get("has_more", False)
            or actual.get("error") != supplied.get("error")
            or bool(actual.get("text")) and not findings.get("build_answer_prompt")
        ):
            add("compose_answer", "answer_inconsistent_with_prompt",
                "build_answer_prompt.output" if out else "compose_answer.input",
                "compose_answer.output")

    # Эталон, предложенный моделью и принятый кодом, проверяется теми же наблюдаемыми полями.
    # Расхождение с эталоном модели — сбой, только если итог агента противоречит эталону: лишний фильтр
    # или другая формулировка запроса при верном итоге не делают шаг неверным.
    if (advanced and reference and reference.get("basis") == "model" and not findings and source is not None
            and not final_is_valid(trace, source, set(reference.get("doc_ids", [])), reference.get("action"))):
        schema = (parse_step.get("input") or {}).get("schema", [])
        expected_action = parse_action(reference.get("action"))
        if parsed and expected_action and parsed.get("action") != expected_action:
            add("parse_query", "expected_action_mismatch", "parse_query.output.action",
                expected=expected_action)
        wanted = {k: v for k, v in reference.get("filters", {}).items() if k in schema}
        if parsed and any(parsed.get("filters", {}).get(k) != v for k, v in wanted.items()):
            add("parse_query", "expected_filter_missing", "parse_query.input.schema", "parse_query.output.filters",
                expected=wanted)
        if rank_out and source is not None and "parse_query" not in findings:
            current = rank_out.get("doc_ids", [])
            scope = eligible_documents(trace, source, filters)
            for doc_id in reference.get("doc_ids", []):
                if doc_id in scope and doc_id not in current:
                    add("search_documents.rank", "expected_document_missing", "search_documents.rank.output.doc_ids",
                        "search_documents.input.filters", "trace.metadata.user_id", f"source:{doc_id}")

    return findings


def step_value(trace, step):
    span = trace["spans"].get(step, {})
    output = span.get("output")
    if step == "search_documents":
        return output, span.get("metadata", {}).get("db")
    if step == "build_parse_prompt":
        return output, span.get("metadata", {}).get("prompt_version")
    return output


def analyze(trace_id, complaint, sandbox, *, mode="service", limits=None, model=None, reference_matches=None):
    rt = Runtime(limits or Limits())
    findings = {}
    trace, source, index = None, None, None
    missing, problems, tests, replay_runs = [], [], [], []
    code_available = False
    verdicts = {name: "unverified" for name in STEPS}
    status, failure_type, root, secondary = "unresolved", None, None, []
    selected = []
    reference, rejected = None, []
    expected_action = None

    def run_tool(name, fn, *args):
        try:
            return rt.call(name, fn, *args)
        except ToolError as exc:
            problems.append({"tool": name, "error": exc.code})
            if exc.code == "budget_exhausted":
                raise
            return None

    def replay(overrides, required):
        for _ in range(2):
            try:
                row = rt.call("replay", sandbox.replay, overrides)
                failed = observe(row, source, index, complaint, advanced=True, code_available=code_available,
                                 reference=reference)
                correct = (reference_matches(row) if reference_matches
                           else final_is_valid(row, source, required, expected_action))
                replay_runs.append({
                    "trace_id": row["trace_id"], "substitutions": list(overrides),
                    "overrides_sha256": sha256(json_bytes(overrides)),
                    "final_sha256": sha256(json_bytes(row["final"])),
                    "failed_steps": normalized_root(failed), "correct": correct,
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
            missing.extend(missing_io(trace))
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
            findings = observe(trace, source, index, complaint, advanced=mode != "baseline", code_available=code_available)
            if source is not None:
                reference = rules_reference(trace, source, complaint)
            if mode != "baseline" and model and not findings and not missing and source is not None:
                # Правила не нашли нарушений: модель предлагает эталон итога, код проверяет его по источнику.
                context = {"query": trace["session"]["query"], "context": trace["session"]["context"],
                           "parse": {k: v for k, v in (trace["spans"].get("parse_query", {}).get("output") or {}).items()
                                     if k in ("action", "search_text", "filters", "order_by")},
                           "final": {"action": trace["final"]["action"], "has_more": trace["final"]["has_more"],
                                     "doc_ids": [row["doc_id"] for row in trace["final"]["results"]]},
                           "catalog": owner_catalog(trace, source)}
                try:
                    result = rt.call("propose_reference", model.propose_reference, context, complaint,
                                     reserve=model.reserve)
                    if result["error"]:
                        problems.append({"tool": "propose_reference", "error": result["error"]})
                    proposed, rejected = verify_reference(trace, source, result["reference"])
                    if proposed:
                        if reference:
                            proposed["doc_ids"] = list(dict.fromkeys(reference["doc_ids"] + proposed["doc_ids"]))[:5]
                            proposed["filters"] = reference["filters"] | proposed["filters"]
                        reference = proposed
                        findings = observe(trace, source, index, complaint, advanced=True,
                                           code_available=code_available, reference=reference)
                except ToolError as exc:
                    problems.append({"tool": "propose_reference", "error": exc.code})
                    if exc.code == "budget_exhausted":
                        raise
            expected_action = (reference or {}).get("action")
            verdicts = {name: ("fail" if name in findings else "absent" if name not in trace["spans"] and
                              "required_spans" not in missing else "ok" if "output" in trace["spans"].get(name, {})
                              else "unverified") for name in STEPS}
            selected = normalized_root(findings)[:rt.limits.hypotheses]
            if mode == "baseline" and missing:
                selected = []
            if selected:
                root = selected[0]
                failure_type, status = TYPES[root], "probable"
                secondary = [{"step": step, "failure_type": TYPES[step]} for step in selected[1:]]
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
                    root, failure_type = selected[0], TYPES[selected[0]]
                    secondary = [{"step": step, "failure_type": TYPES[step]} for step in selected[1:]]
            # «Сбой не найден» только при полном эталоне итога: файл из жалобы или проверенное предложение модели.
            # Явные ограничения запроса проверяют итог лишь частично (не видят историю), поэтому их мало (К3, К4).
            if (not missing and not findings and reference
                    and reference["kind"] in {"named_document", "model_reference"}
                    and final_is_valid(trace, source, set(reference["doc_ids"]), expected_action)):
                status, failure_type = "probable", "none"
            if mode in {"service", "known"} and selected and not missing:
                generation_spans = [span for span in trace["spans"].values() if "model" in span]
                pinned = bool(generation_spans) and all(span["model_parameters"]["temperature"] == 0 and
                             span["model"] == AGENT_MODEL for span in generation_spans)
                n, high, low = (3, 3, 0) if pinned else (5, 4, 1)
                required = required_results(trace, source, complaint) | set((reference or {}).get("doc_ids", []))
                basis = trace
                overrides = {}
                originals = None
                # Поздняя подстановка может скрыть более ранний сбой в том же трейсе.
                for step in normalized_root(selected):
                    value = replacement(step, basis, source, required, reference)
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
                        root, failure_type, status = candidate_root, TYPES[candidate_root], "confirmed"
                        secondary = [{"step": name, "failure_type": TYPES[name]} for name in list(overrides)[1:]]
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
        artifact = evidence_artifact(trace, source, index, code_available=code_available, schema=SCHEMA, complaint=complaint)
        evidence = [ref for item in findings.values() for ref in item["evidence"]]
        if not evidence and "search_documents" in trace["spans"]:
            tool = trace["spans"]["search_documents"]
            if "output" in tool:
                evidence.append("search_documents.output.results")
            else:
                evidence.append("search_documents.metadata.results_count")
        if not evidence and "output" in trace["spans"].get("parse_query", {}):
            evidence.append("parse_query.output")
        if failure_type == "none" and source is not None:
            evidence.append(f"source:owner={trace['metadata']['user_id']}")
        for step in STEPS:
            if verdicts[step] in {"ok", "fail"} and "output" in trace["spans"].get(step, {}):
                evidence.append(f"{step}.output")
        for finding in findings.values():
            for claim in finding["claims"]:
                if claim["document"]:
                    claim["document_evidence"] = document_evidence(artifact, claim["document"])
        citations = [cite(artifact, ref) or {"ref": ref, "pointer": None, "value_sha256": None}
                     for ref in dict.fromkeys(evidence)]
        evidence = [item["ref"] for item in citations]
    return {
        "analysis_id": rt.analysis_id, "trace_id": trace_id, "mode": mode,
        "status": status, "failure_type": failure_type, "root_step": root, "secondary": secondary,
        "step_verdicts": verdicts, "findings": [findings[name] for name in STEPS if name in findings],
        "evidence": evidence, "citations": citations, "missing": sorted(set(missing)), "problems": problems,
        "reference": reference and dict(reference, rejected=rejected),
        "replay": tests, "replay_runs": replay_runs,
        "termination": rt.stop or ("insufficient_data" if missing else
                                   "replay_failed" if any(problem["error"] == "replay_failed" for problem in problems)
                                   else "completed"),
        "duration_ms": (perf_counter() - rt.started) * 1000, "cost_usd": rt.cost, "events": rt.events,
        "replay_count": rt.replays, "limits": asdict(rt.limits),
    }
