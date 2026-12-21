"""Проверяемые утверждения диагноста. Здесь нет эталонов или ID из eval-сета."""
from ..common import bounded_history
from ..corpus import matches
from ..evidence import lookup, verify_citation
from .junkie_documents import (
    content_candidate,
    excluded_copy,
    lost_terms,
    result_ids,
    unmatched_excerpt,
    valid_doc_ids,
)
from .junkie_reference import (
    eligible_documents,
    explicit_order,
    literal_search,
    named_document,
    needs_list,
    required_results,
    selected_document,
    stated_filters,
)

# Поля, которые должны быть доступны для независимой проверки причины.
SEARCH_PROOF = ("parse_query", "parse_query.input", "parse_query.output", "search_documents.input",
                "search_documents.output")
TARGET_PROOF = (*SEARCH_PROOF, "request.complaint", "source:{doc}", "trace.metadata.user_id",
                "session.query", "trace.metadata.now")
PROOFS = {
    "foreign_excerpt": ("search_documents", "search_documents.output.results", "source:{doc}", "trace.metadata.user_id"),
    "unexpected_duplicate": ("search_documents.rank", "source:{doc}", "index:{doc}",
                             "search_documents.rank.output.doc_ids", "trace.metadata.user_id", "session.query"),
    "content_not_found": ("search_documents.rank", "source:{doc}", "search_documents.input.filters",
                          "search_documents.rank.output.doc_ids", "session.query", "trace.metadata.user_id"),
    "changed_prompt_query": ("build_parse_prompt", "session.query", "build_parse_prompt.output.query"),
    "changed_source": ("search_documents", "search_documents.output.results", "source:{doc}", "trace.metadata.user_id"),
    "unrequested_filter": SEARCH_PROOF,
    "extra_search_words": SEARCH_PROOF,
    "lost_search_terms": (*SEARCH_PROOF, "source:{doc}", "trace.metadata.user_id"),
    "target_filtered_out": TARGET_PROOF,
    "target_missing_after_rewrite": TARGET_PROOF,
    "lost_time_or_history": ("build_parse_prompt", "build_parse_prompt.output", "trace.metadata.now", "session.context"),
    "changed_context": ("build_parse_prompt", "build_parse_prompt.output.context", "session.context"),
    "template_revision": ("build_parse_prompt", "build_parse_prompt.output", "build_parse_prompt.metadata.prompt_version", "git:prompts/parse.md"),
    "changed_schema": ("build_parse_prompt", "build_parse_prompt.output.schema", "git:schema"),
    "explicit_filter_missing": ("parse_query", "parse_query.input", "parse_query.output.filters"),
    "explicit_order_missing": ("parse_query", "parse_query.input.query", "parse_query.output.order_by"),
    "wrong_history_selection": ("parse_query", "parse_query.output", "session.query", "session.context",
                                "trace.metadata.user_id", "source:{doc}"),
    "wrong_history_rank": ("search_documents.rank", "search_documents.rank.output", "session.query",
                           "session.context", "trace.metadata.user_id", "source:{doc}"),
    "rank_error": ("search_documents.rank", "search_documents.rank.level"),
    "tool_error": ("search_documents", "search_documents.level"),
    "invalid_tool_results": ("search_documents", "search_documents.output.results"),
    "duplicate_tool_results": ("search_documents", "search_documents.output.results"),
    "overflow_mismatch": ("search_documents", "search_documents.output.has_more", "search_documents.rank.output.count"),
    "foreign_document_read": ("search_documents", "search_documents.metadata.read_doc_ids", "trace.metadata.user_id", "source:{doc}"),
    "filters_or_owner_mismatch": ("search_documents", "search_documents.output.results", "search_documents.input.filters", "trace.metadata.user_id", "source:{doc}"),
    "masked_db_error": ("search_documents", "search_documents.db.query.level", "search_documents.output.status"),
    "invalid_arguments_retry": ("search_documents", "search_documents[1].status_message", "search_documents[2].input"),
    "changed_tool_arguments": ("search_documents", "search_documents.input", "search_documents.db.query.input"),
    "source_candidates_missing": ("search_documents.rank", "search_documents.rank.output.doc_ids", "search_documents.input.filters", "trace.metadata.user_id", "source:{doc}", "session.query", "request.complaint"),
    "named_document_missing": ("search_documents.rank", "search_documents.output.results", "search_documents.input.filters", "trace.metadata.user_id", "source:{doc}", "session.query", "request.complaint"),
    "results_lost": ("build_answer_prompt", "search_documents.output.results", "build_answer_prompt.output.data"),
    "result_payload_changed": ("build_answer_prompt", "search_documents.output", "build_answer_prompt.output.data"),
    "lost_overflow": ("build_answer_prompt", "search_documents.output", "build_answer_prompt.output.data"),
    "untrusted_data_in_system_prompt": ("build_answer_prompt", "build_answer_prompt.output.system", "git:prompts/answer.md"),
    "unexpected_ids_or_overflow": ("compose_answer", "compose_answer.input", "compose_answer.output"),
    "answer_inconsistent_with_prompt": ("compose_answer", "compose_answer.input", "compose_answer.output"),
    # Эталон предложен моделью и принят кодом; ожидаемое значение хранится в самом утверждении.
    "missing_list": ("parse_query", "parse_query.output", "session.query", "session.context"),
    "expected_action_mismatch": ("parse_query", "parse_query.output.action"),
    "expected_filter_missing": ("parse_query", "parse_query.input.schema", "parse_query.output.filters"),
    "expected_document_missing": ("search_documents.rank", "search_documents.rank.output.doc_ids",
                                  "search_documents.input.filters", "trace.metadata.user_id", "source:{doc}"),
}


def refs_for(reason, doc):
    return [ref.format(doc=doc) for ref in PROOFS[reason][1:]]


def make_claims(step, reason, evidence, expected=None):
    needs_doc = "source:{doc}" in PROOFS[reason]
    docs = list(dict.fromkeys(ref[7:].split(".")[0] for ref in evidence
                              if ref.startswith("source:") and ref[7:] not in {"format"} and "=" not in ref))
    extra = {"expected": expected} if expected is not None else {}
    return [{"step": step, "predicate": reason, "document": doc, "refs": refs_for(reason, doc), **extra}
            for doc in (docs if needs_doc else [None])]


def holds(claim, values, artifact):
    reason = claim["predicate"]
    a, *rest = values
    if reason == "foreign_excerpt":
        document, owner = rest
        return document["owner_id"] == owner and any(
            row["doc_id"] == claim["document"] and unmatched_excerpt(document, row) for row in a)
    if reason == "unexpected_duplicate":
        indexed, ranked, owner, _ = rest
        return a["owner_id"] == owner and claim["document"] not in ranked and excluded_copy(a, indexed)
    if reason == "content_not_found":
        filters, ranked, _, owner = rest
        docs = eligible_documents(artifact["trace"], artifact["source_manifest"], filters)
        return not ranked and a["owner_id"] == owner and content_candidate(artifact["trace"], docs) == claim["document"]
    if reason == "changed_prompt_query":
        return a != rest[0]
    if reason == "changed_source":
        document, owner = rest
        return document["owner_id"] == owner and any(
            row["doc_id"] == claim["document"] and row["source"] and row["source"] != document["path"]
            for row in a)
    if reason in {"unrequested_filter", "target_filtered_out", "extra_search_words", "target_missing_after_rewrite",
                  "lost_search_terms"}:
        parsed, arguments, output = rest[:3]
        if (output["status"] != "ok" or not isinstance(output["results"], list)
                or arguments["filters"] != parsed["filters"]
                or arguments["query"] != parsed["search_text"]):
            return False
        results = output["results"]
        if reason == "lost_search_terms":
            document, owner = rest[3:]
            return (document["owner_id"] == owner
                    and lost_terms(a, parsed, results, artifact["source_manifest"]) == claim["document"])
        candidate = literal_search(a, parsed, artifact["source_manifest"])
        if reason == "extra_search_words":
            return not results and candidate["search_text"] != parsed["search_text"]
        changed_filter = candidate["filters"] != parsed["filters"]
        if reason == "unrequested_filter":
            return not results and changed_filter
        complaint, document, owner, query, now = rest[3:]
        if not results or query != a["query"] or now != a.get("now"):
            return False
        target = required_results(artifact["trace"], artifact["source_manifest"], complaint,
                                  strict=claim.get("strict_name", False))
        shown = {row["doc_id"] for row in results}
        if document["owner_id"] != owner or claim["document"] not in target - shown:
            return False
        if reason == "target_filtered_out":
            return changed_filter and not matches(document, parsed["filters"])
        return candidate["search_text"] != parsed["search_text"]
    if reason == "lost_time_or_history":
        now, history = rest
        return bool(now and not a.get("now")) or len(a["context"]) != len(bounded_history(history))
    if reason == "changed_context":
        return a != bounded_history(rest[0])
    if reason == "template_revision":
        version, template = rest
        return a["template"] != template["text"] or version != template["sha256"]
    if reason == "changed_schema":
        return a != rest[0]
    if reason == "explicit_filter_missing":
        return any(k in a["schema"] and rest[0].get(k) != v for k, v in stated_filters(a["query"], a.get("now")).items())
    if reason == "explicit_order_missing":
        return bool(explicit_order(a)) and rest[0] != explicit_order(a)
    if reason == "missing_list":
        return needs_list(artifact["trace"]) and a.get("action") != "clarify"
    if reason in {"wrong_history_selection", "wrong_history_rank"}:
        choice = selected_document(artifact["trace"], artifact["source_manifest"], strict=True)
        if not choice or choice != claim["document"]:
            return False
        if reason == "wrong_history_selection":
            return a.get("action") != "search" or a.get("selected_ids") != [choice]
        return a.get("doc_ids") != [choice] or a.get("count") != 1
    if reason == "expected_action_mismatch":
        return a != claim["expected"]
    if reason == "expected_filter_missing":
        filters = rest[0] or {}
        return any(k in a and filters.get(k) != v for k, v in claim["expected"].items())
    if reason == "expected_document_missing":
        filters, owner, document = rest
        return (document["owner_id"] == owner and document["searchable"] and matches(document, filters)
                and claim["document"] not in a)
    if reason in {"rank_error", "tool_error"}:
        return a == "ERROR"
    if reason == "invalid_tool_results":
        return not valid_doc_ids(a) or len(a) > 5 or any(not row.get("source") for row in a)
    if reason == "duplicate_tool_results":
        return len({row["doc_id"] for row in a}) < len(a)
    if reason == "overflow_mismatch":
        return a != (rest[0] > 5)
    if reason == "foreign_document_read":
        owner, document = rest
        return claim["document"] in a and document["owner_id"] != owner
    if reason in {"filters_or_owner_mismatch", "source_candidates_missing", "named_document_missing"}:
        filters, owner, document = rest[:3]
        eligible = document["owner_id"] == owner and matches(document, filters)
        ids = a if reason == "source_candidates_missing" else [row["doc_id"] for row in a]
        if reason == "filters_or_owner_mismatch":
            return claim["document"] in ids and not eligible
        if not eligible or not document["searchable"] or claim["document"] in ids:
            return False
        query, complaint = rest[3:]
        source = eligible_documents(artifact["trace"], artifact["source_manifest"], filters)
        if named_document(query, complaint, source, strict=claim.get("strict_name", False)) == claim["document"]:
            return True
        tool = artifact["trace"]["spans"]["search_documents"]
        snapshot = artifact["index_snapshot"]
        if reason != "source_candidates_missing" or snapshot is None or not filters or tool["input"]["query"] or tool["input"].get("selected_ids") or tool["output"]["results"]:
            return False
        indexed = snapshot.get(claim["document"])
        return indexed is None or any(indexed.get(k) != document.get(k) for k in ("searchable", "content_events", "uploaded_at"))
    if reason == "masked_db_error":
        return a == "ERROR" and rest[0] == "ok"
    if reason == "invalid_arguments_retry":
        return a == "invalid_arguments" and isinstance(rest[0], dict)
    if reason == "changed_tool_arguments":
        return any(a.get(k) != rest[0].get(k) for k in ("query", "filters"))
    if reason == "results_lost":
        return len(a) != len(rest[0].get("results", []))
    if reason == "result_payload_changed":
        return any(a.get(k) != rest[0].get(k) for k in ("results", "error"))
    if reason == "lost_overflow":
        return a.get("has_more") != rest[0].get("has_more")
    if reason == "untrusted_data_in_system_prompt":
        return a != rest[0]["text"]
    data = (a.get("prompt") or {}).get("data", {})
    answer = rest[0]
    if reason == "unexpected_ids_or_overflow":
        supplied_ids = set(result_ids(data.get("results")))
        return any(doc_id not in supplied_ids for doc_id in result_ids(answer["results"])) or bool(
            data.get("has_more") and not answer["has_more"])
    if reason == "answer_inconsistent_with_prompt":
        return a["action"] == "search" and (
            answer["results"] != data.get("results", []) or answer["has_more"] != data.get("has_more", False)
            or answer.get("error") != data.get("error") or bool(answer.get("text")))
    return False


def document_evidence(artifact, doc):
    source = artifact["source_manifest"] or {}
    snapshot = artifact["index_snapshot"]
    rank = artifact["trace"]["spans"].get("search_documents.rank", {}).get("output")
    evidence = {"source": doc in source, "index": doc in snapshot if snapshot is not None else None,
                "rank": doc in rank["doc_ids"] if rank and "doc_ids" in rank else None}
    record = source.get(doc, {})
    if record.get("excerpt") or record.get("query_hits"):
        evidence.update({key: record[key] for key in ("sha256", "excerpt", "query_hits", "similar") if key in record})
        indexed = (snapshot or {}).get(doc, {})
        if indexed.get("duplicate_of"):
            evidence["duplicate_of"] = indexed["duplicate_of"]
    return evidence


def supported(report, artifact):
    """Каждый fail и каждая заявленная причина должны иметь истинное утверждение."""
    failed = {step for step, verdict in report["step_verdicts"].items() if verdict == "fail"}
    findings = report["findings"]
    if not failed or failed != {f["step"] for f in findings} or report["root_step"] not in failed:
        return False
    citations = {c["ref"]: c for c in report["citations"]}
    try:
        for finding in findings:
            claims = finding.get("claims", [])
            if not claims or {c["predicate"] for c in claims} != set(finding["reasons"]):
                return False
            for claim in claims:
                reason, doc = claim["predicate"], claim["document"]
                step = PROOFS[reason][0]
                if step != claim["step"] or step != finding["step"] or claim["refs"] != refs_for(reason, doc):
                    return False
                if doc and claim.get("document_evidence") != document_evidence(artifact, doc):
                    return False
                if any(not verify_citation(artifact, citations[ref]) for ref in claim["refs"]):
                    return False
                if not holds(claim, [lookup(artifact, ref) for ref in claim["refs"]], artifact):
                    return False
    except (KeyError, IndexError, TypeError, ValueError):
        return False
    return True
