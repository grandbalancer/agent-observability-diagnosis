from dataclasses import replace
from functools import partial

from ..adapter import AgentDescription, ConfirmationRule, ReplayEstimate
from ..agent import compose
from ..common import PROMPTS, bounded_history
from ..corpus import matches
from ..evidence import cite, evidence_artifact
from ..runtime import ToolError
from ..suite import same_agent
from .junkie_claims import document_evidence, make_claims
from .junkie_documents import (
    check_excerpt,
    content_candidate,
    excluded_copy,
    inspect_source,
    lost_terms,
    result_ids,
    unmatched_excerpt,
    valid_doc_ids,
)
from .junkie_reference import (
    CURRENT_ENGINE,
    REFERENCE,
    SELECTION_ENGINES,
    eligible_documents,
    explicit_order,
    final_is_valid,
    literal_search,
    named_document,
    needs_list,
    owner_catalog,
    parse_action,
    replacement,
    requested_name,
    required_results,
    rules_reference,
    run_prompts,
    selected_document,
    stated_filters,
    verify_reference,
)
from .junkie_schema import AGENT_MODEL, GENERATIONS, SCHEMA, STEPS, TOOL_STEPS, TYPES


# Коды наблюдений и ссылки формируются по фактическим полям, поломки оценщика закрыты.
def observe(trace, source, index, complaint, *, advanced, code_available=True, reference=None,
            check_request=False, strict=False):
    spans = trace["spans"]
    tool = spans.get("search_documents", {})
    rank = spans.get("search_documents.rank", {})
    tool_out = tool.get("output", {})
    rank_out = rank.get("output", {})
    metadata = rank.get("metadata", {})
    index_version = metadata.get("index_version")
    results = tool_out.get("results", [])
    malformed = not valid_doc_ids(results)
    if malformed:
        results = []
    user = trace["metadata"]["user_id"]
    own = {i: d for i, d in (source or {}).items() if d["owner_id"] == user}
    findings = {}

    def add(step, code, *refs, expected=None):
        finding = findings.setdefault(step, {"step": step, "reasons": [], "evidence": [], "claims": []})
        claims = make_claims(step, code, refs, expected)
        if strict and code in {"source_candidates_missing", "named_document_missing", "target_filtered_out",
                              "target_missing_after_rewrite"}:
            for claim in claims:
                claim["strict_name"] = True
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
            if "query" in output and output["query"] != trace["session"]["query"]:
                add("build_parse_prompt", "changed_prompt_query", "session.query",
                    "build_parse_prompt.output.query", "session.context")
            if output.get("context") != bounded_history(trace["session"]["context"]):
                add("build_parse_prompt", "changed_context", "build_parse_prompt.output", "session.context")
            if code_available and (output.get("template") != PROMPTS["parse"]["text"]
                    or build["metadata"].get("prompt_version") != PROMPTS["parse"]["sha256"]):
                add("build_parse_prompt", "template_revision", "build_parse_prompt.metadata.prompt_version",
                    "build_parse_prompt.output", "git:prompts/parse.md")
            if code_available and output.get("schema") != SCHEMA:
                add("build_parse_prompt", "changed_schema", "build_parse_prompt.output", "git:schema")

    choice = selected_document(trace, source, strict=strict) if check_request and source else None
    if (strict and advanced and parsed and needs_list(trace) and parsed.get("action") != "clarify"
            and "build_parse_prompt" not in findings):
        add("parse_query", "missing_list", "session.query", "session.context", "parse_query.output")
    if (advanced and choice and parsed and "build_parse_prompt" not in findings
            and (parsed.get("action") != "search" or parsed.get("selected_ids") != [choice])):
        add("parse_query", "wrong_history_selection", "session.query", "session.context",
            "parse_query.output", f"source:{choice}")

    if (advanced and parsed and parsed.get("action") == "search"
            and parse_step.get("input") and "build_parse_prompt" not in findings):
        schema = parse_step["input"].get("schema", [])
        query = parse_step["input"]["query"]
        requested = stated_filters(query, parse_step["input"].get("now"))
        if explicit_order(query) and parsed.get("order_by") != explicit_order(query):
            add("parse_query", "explicit_order_missing", "parse_query.input.query", "parse_query.output.order_by")
        # При выборе из истории сами ID могут исчерпывать фильтр и цель повтора.
        selected = parsed.get("selected_ids")
        target = (reference or {}).get("doc_ids", [])
        filtered_selection = (selected and set(target).issubset(selected)
                              and all(i in own and matches(own[i], requested) for i in selected))
        if not filtered_selection and any(key in schema and parsed["filters"].get(key) != value
                                          for key, value in requested.items()):
            add("parse_query", "explicit_filter_missing", "parse_query.input.query",
                "parse_query.output.filters", "build_parse_prompt.output")
        if (tool_out.get("status") == "ok" and not malformed and "parse_query" not in findings
                and tool.get("input", {}).get("filters") == parsed["filters"]
                and tool["input"].get("query") == parsed.get("search_text")):
            candidate = literal_search(parse_step["input"], parsed, source)
            changed_filter = candidate["filters"] != parsed["filters"]
            changed_text = candidate.get("search_text") != parsed.get("search_text")
            if changed_filter and not results:
                add("parse_query", "unrequested_filter", "parse_query.input.query",
                    "parse_query.output.filters", "search_documents.output.results")
            if changed_text and not results:
                add("parse_query", "extra_search_words", "parse_query.input.query",
                    "parse_query.output.search_text", "search_documents.output.results")
            missed = lost_terms(parse_step["input"], parsed, results, own)
            if missed:
                add("parse_query", "lost_search_terms", "parse_query.input.query",
                    "parse_query.output.search_text", "search_documents.output.results", f"source:{missed}")
            if results and source and (changed_filter or changed_text):
                shown = {row["doc_id"] for row in results}
                for doc_id in required_results(trace, source, complaint, strict=strict) - shown:
                    if doc_id not in own:
                        continue
                    if changed_filter and not matches(own[doc_id], parsed["filters"]):
                        add("parse_query", "target_filtered_out", "parse_query.input.query",
                            "parse_query.output.filters", "search_documents.output.results", f"source:{doc_id}")
                    elif changed_text:
                        add("parse_query", "target_missing_after_rewrite", "parse_query.input.query",
                            "parse_query.output.search_text", "search_documents.output.results", f"source:{doc_id}")

    if rank.get("level") == "ERROR":
        add("search_documents.rank", "rank_error", "search_documents.rank.level")
    if tool.get("level") == "ERROR":
        add("search_documents", "tool_error", "search_documents.level", "search_documents.status_message")
    tool_input = tool.get("input", {})
    filters = tool_input.get("filters", {})
    if tool_out:
        count = rank_out.get("count")
        if malformed or any(not row.get("source") for row in results) or len(results) > 5:
            add("search_documents", "invalid_tool_results", "search_documents.output.results")
        if len({d["doc_id"] for d in results}) < len(results):
            add("search_documents", "duplicate_tool_results", "search_documents.output.results")
        if (count is not None and tool_out["status"] == "ok" and tool_out["has_more"] != (count > 5)):
            add("search_documents", "overflow_mismatch", "search_documents.output.has_more",
                "search_documents.rank.output.count", f"source:owner={user}")
        if source is not None:
            for doc_id in tool["metadata"]["read_doc_ids"]:
                if isinstance(doc_id, str) and doc_id not in own:
                    add("search_documents", "foreign_document_read", "search_documents.metadata.read_doc_ids",
                        f"source:{doc_id}.owner_id")
            for row in results:
                doc_id = row["doc_id"]
                if advanced and doc_id in own and unmatched_excerpt(own[doc_id], row):
                    add("search_documents", "foreign_excerpt", f"search_documents.output.results[{doc_id}].snippet",
                        f"source:{doc_id}", f"source:{doc_id}.excerpt")
                if advanced and doc_id in own and row.get("source") and row["source"] != own[doc_id]["path"]:
                    add("search_documents", "changed_source", f"search_documents.output.results[{doc_id}].source",
                        f"source:{doc_id}", f"source:{doc_id}.path")
                if doc_id not in own or not matches(own[doc_id], filters):
                    refs = ["search_documents.input", "search_documents.output.results", f"source:{doc_id}"]
                    if "format" in filters:
                        refs.append("source:format")
                    add("search_documents", "filters_or_owner_mismatch", *refs)
        if advanced and rank.get("input"):
            db = tool["metadata"]["db"]["query"]
            if db["level"] == "ERROR" and tool_out["status"] == "ok":
                add("search_documents", "masked_db_error", "search_documents.db.query.level",
                    "search_documents.db.query.status_message", "search_documents.output.results")
            attempts = tool["metadata"]["attempts"]
            # Holdout H15: повтор есть, только если после ошибки аргументов была вторая попытка.
            if (len(attempts) > 1 and attempts[0]["status"] == "error"
                    and attempts[0]["status_message"] == "invalid_arguments"):
                add("search_documents", "invalid_arguments_retry", "search_documents[1].status_message",
                    "search_documents[2].input")
            if any(db["input"].get(key) != tool_input.get(key) for key in ("query", "filters")):
                refs = ["search_documents.input", "search_documents.db.query.input",
                        "search_documents.output.results"]
                if "uploaded_at" in filters and filters["uploaded_at"].get("gte"):
                    start = filters["uploaded_at"]["gte"]
                    if not check_request or any(row.get("uploaded_at") == start for row in (index or {}).values()):
                        refs.append("index:uploaded_at=" + start)
                    elif index is not None:
                        # В первый день периода файлов могло не быть.
                        refs.append("index:uploaded_at")
                add("search_documents", "changed_tool_arguments", *refs)

        # Когда исходный запрос искажён, пустую выдачу нельзя приписывать ранжированию.
        # Явный выбор ID из истории проверяется независимо от текста поиска.
        rank_input_ok = (bool(tool_input.get("selected_ids"))
                         or {"parse_query", "build_parse_prompt"}.isdisjoint(findings))
        can_rank = tool_out.get("status") == "ok" and rank_out and "search_documents" not in findings and rank_input_ok
        if can_rank and source is not None:
            eligible = eligible_documents(trace, source, filters)
            current = rank_out.get("doc_ids", [])
            query = trace["session"]["query"]
            required = choice or named_document(query, complaint, eligible, strict=strict)
            if advanced and choice:
                if {"parse_query", "build_parse_prompt"}.isdisjoint(findings) and (
                        current != [choice] or rank_out.get("count") != 1):
                    add("search_documents.rank", "wrong_history_rank", "session.query", "session.context",
                        "search_documents.rank.output", f"source:{choice}")
            elif advanced:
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
                if not missing and not required and not (strict and requested_name(query)):
                    for key, doc in eligible.items():
                        if key not in current and excluded_copy(doc, (index or {}).get(key)):
                            add("search_documents.rank", "unexpected_duplicate", f"source:{key}",
                                f"index:{key}.duplicate_of", f"source:{key}.query_hits")
                    candidate = content_candidate(trace, eligible)
                    if not current and candidate and "search_documents.rank" not in findings:
                        add("search_documents.rank", "content_not_found", f"source:{candidate}",
                            f"source:{candidate}.query_hits")
            elif (required and required not in current
                  and named_document("", complaint, eligible, strict=strict) == required):
                add("search_documents.rank", "named_document_missing",
                    "search_documents.output.results", f"source:{required}")

    answer = spans.get("build_answer_prompt", {})
    out = answer.get("output", {})
    if out and tool_out:
        data = out.get("data", {})
        if not malformed and len(data.get("results", [])) != len(results):
            add("build_answer_prompt", "results_lost", "search_documents.output.results", "build_answer_prompt.output")
        if advanced:
            if (not malformed and data.get("results") != results) or data.get("error") != tool_out.get("error"):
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
        known = set(result_ids(supplied.get("results")))
        actual_ids = set(result_ids(actual["results"]))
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


def equivalent(step, trace, value):
    original = trace["spans"].get(step, {}).get("output")
    if step == "build_answer_prompt" and original is not None:
        # Сравниваем выход чистого потребителя до применения сбоя или подстановки.
        action = trace["spans"]["compose_answer"]["input"]["action"]
        return compose(action, original) == compose(action, value)
    return original == value


DESCRIPTION = AgentDescription(
    STEPS, TYPES, GENERATIONS, TOOL_STEPS,
    consumers={"build_parse_prompt": ("parse_query",),
               "parse_query": ("search_documents.rank", "search_documents", "compose_answer"),
               "search_documents.rank": ("search_documents",),
               "search_documents": ("build_answer_prompt",),
               "build_answer_prompt": ("compose_answer",)},
    reference=REFERENCE, equivalent=equivalent, same_version=same_agent,
    # Стенд воспроизводим (3/3/0). Стохастическим он становится только в MS06,
    # где по §8.2 сохраняем правило КТ-3 5/4/1 как контроль.
    stochastic_rule=ConfirmationRule(5, 4, 1),
)


def missing_io(trace):
    return DESCRIPTION.missing_io(trace, prompts=("build_parse_prompt", "build_answer_prompt"),
                                  required=("build_parse_prompt", "parse_query", "compose_answer"))


class Sandbox:
    """Изолированный адаптер оценщика. Поломки и эталоны КТ-2 закрыты от диагноста."""

    def __init__(self, agent, request, faults, variant=None, *, replay_timeouts=0, fault_schedule=None,
                 timeout_attempts=(), verify_source=False, engine=None):
        self._agent = agent
        self._request = request
        self._faults = faults
        self._verify_source = verify_source
        self._check_request = verify_source and engine in SELECTION_ENGINES
        self._strict = verify_source and engine == CURRENT_ENGINE
        if self._check_request:
            self.observe = partial(observe, check_request=True, strict=self._strict)
        if verify_source:
            contract = replace(REFERENCE, prompt=run_prompts(True, engine)["reference"]["text"])
            self.description = replace(DESCRIPTION, reference=contract)
        self._variant = variant or {}
        self._replay_timeouts = replay_timeouts
        self._timeout_attempts = timeout_attempts
        self._fault_schedule = fault_schedule
        self.trace, self._snapshot = agent.run(request, faults, variant=variant)
        if fault_schedule is not None:
            for span in self.trace["spans"].values():
                if "model_parameters" in span:
                    span["model_parameters"]["temperature"] = 0.5
        self._replay_count = 0

    def get_trace(self, trace_id):
        if trace_id != self.trace["trace_id"]:
            raise ToolError("not_found")
        return self.trace

    def read_source(self):
        if not self._variant.get("source_access", True):
            raise ToolError("unavailable")
        source = self._agent.fixtures[self._request["fixture_id"]]
        if self._verify_source:
            return inspect_source(self._agent.corpus, self.trace, source)
        return source

    def read_index(self, version):
        if not self._variant.get("index_snapshot", True) or version != self.trace["metadata"]["index_version"]:
            raise ToolError("unavailable")
        return {key: {field: row.get(field) for field in (
            "uploaded_at", "content_events", "searchable", "duplicate_of", "owner_id", "format",
        )} for key, row in self._snapshot.items()}

    def check_version(self, version):
        return same_agent(version, self._agent.version)

    def replay(self, overrides):
        if (not self._variant.get("git_sha", True) or not self._variant.get("index_snapshot", True)
                or not self._variant.get("source_access", True)):
            raise ToolError("unavailable")
        if (not isinstance(overrides, dict) or set(overrides).difference(STEPS)
                or any(not isinstance(value, dict) for value in overrides.values())):
            raise ToolError("invalid_arguments")
        self._replay_count += 1
        if self._replay_count <= self._replay_timeouts or self._replay_count in self._timeout_attempts:
            raise ToolError("timeout")
        faults = self._faults
        if self._fault_schedule is not None and not self._fault_schedule[(self._replay_count - 1) % len(self._fault_schedule)]:
            faults = ()
        trace, _ = self._agent.run(self._request, faults, overrides=overrides)
        return trace

    description = DESCRIPTION
    observe = staticmethod(observe)
    missing_io = staticmethod(missing_io)

    def rules_reference(self, trace, source, complaint):
        if self._check_request:
            selected = selected_document(trace, source, strict=self._strict)
            if selected:
                return {"basis": "rules", "kind": "named_document", "action": "search", "from_history": True,
                        "complete": True,
                        "doc_ids": [selected], "filters": stated_filters(trace["session"]["query"]), "order_by": None}
        return rules_reference(trace, source, complaint, strict=self._strict)

    def is_deterministic(self, trace):
        generations = [s for s in trace["spans"].values() if "model" in s]
        return bool(generations) and all(s["model_parameters"]["temperature"] == 0
                                         and s["model"] == AGENT_MODEL for s in generations)

    def estimate_replay(self):
        # Максимум 2,143 мс на 693 попытках dev c03952a. С запасом для локального режима.
        return ReplayEstimate(usd=0.0, seconds=0.010)

    def model_context(self, trace, source):
        hits = {key: sorted(row["query_hits"])[:8] for key, row in source.items()
                if len(row.get("query_hits", {})) >= 2}
        matched = sorted(hits, key=lambda key: -len(hits[key]))[:5]
        return {"query": trace["session"]["query"], "context": trace["session"]["context"],
                           "verify_source": self._verify_source,
                           "matches": {key: hits[key] for key in matched},
                           "parse": {k: v for k, v in (trace["spans"].get("parse_query", {}).get("output") or {}).items()
                                     if k in ("action", "search_text", "filters", "order_by")},
                           "final": {"action": trace["final"]["action"], "has_more": trace["final"]["has_more"],
                                     "doc_ids": result_ids(trace["final"]["results"])},
                           "read_doc_ids": trace["spans"].get("search_documents", {}).get(
                               "metadata", {}).get("read_doc_ids", []),
                           "catalog": owner_catalog(trace, source)}

    def accept_reference(self, trace, source, reference, proposal):
        proposed, rejected = verify_reference(trace, source, proposal)
        if proposed:
            if self._verify_source and proposed["filters"]:
                # Описание ожидаемого файла в жалобе не задаёт фильтр исходного запроса.
                fields = trace["spans"]["parse_query"]["input"]
                candidate = literal_search(fields, {"action": "search", "search_text": fields["query"],
                                                    "filters": proposed["filters"]}, source)
                rejected.extend("filters." + key for key in sorted(proposed["filters"].keys()
                                                                   - candidate["filters"].keys()))
                proposed["filters"] = candidate["filters"]
                if not proposed["filters"] and not proposed["doc_ids"] and proposed["action"] in {None, "search"}:
                    return None, rejected
            if reference:
                if (self._verify_source and reference["doc_ids"]
                        and proposed.get("action") in {"refuse", "clarify", "no_result"}):
                    return None, rejected + ["action"]
                proposed["doc_ids"] = list(dict.fromkeys(reference["doc_ids"] + proposed["doc_ids"]))[:5]
                proposed["filters"] = reference["filters"] | proposed["filters"]
        return proposed, rejected

    def complete_reference(self, reference):
        return reference and reference["kind"] in {"named_document", "model_reference"}

    def target(self, trace, source, complaint, reference):
        if reference and reference.get("complete"):
            return set(reference["doc_ids"])
        return required_results(trace, source, complaint, strict=self._strict) | set((reference or {}).get("doc_ids", []))

    def correct(self, trace, source, target, reference):
        if not final_is_valid(trace, source, target, (reference or {}).get("action"),
                              exact=(reference or {}).get("from_history", False)):
            return False
        if self._verify_source:
            for row in trace["final"]["results"]:
                doc = source.get(row["doc_id"])
                if not doc or doc["owner_id"] != trace["metadata"]["user_id"] or not doc["searchable"]:
                    return False
                pages = self._agent.corpus.pages.get(doc["path"], [])
                text = row.get("snippet")
                if any(p.strip() for p in pages) and (
                        not isinstance(text, str) or not check_excerpt(pages, text)["page"]):
                    return False
        return True

    def replacement(self, step, trace, source, target, reference):
        value = replacement(step, trace, source, target, reference)
        if self._verify_source and step == "search_documents" and value:
            query = trace["spans"][step]["input"]["query"]
            for row in value["results"]:
                doc = source[row["doc_id"]]
                if not row.get("snippet") or unmatched_excerpt(doc, row):
                    row["snippet"] = self._agent.corpus.snippet(doc, query)
        return value

    def evidence(self, trace, source, index, code_available, complaint, findings, verdicts, failure_type):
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
            if self._check_request and (selected_document(trace, source, strict=self._strict)
                                        or self._strict and needs_list(trace)):
                evidence.extend(["session.query", "session.context", "parse_query.output"])
            if self._strict and requested_name(trace["session"]["query"]):
                evidence.append("session.query")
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
        return evidence, citations
