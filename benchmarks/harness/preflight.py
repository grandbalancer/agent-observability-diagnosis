import json
from collections import Counter

from .adapters.junkie_schema import AGENT_MODEL, STEPS
from .common import PROMPTS, json_bytes, load_agent_inputs, sha256
from .corpus import matches
from .adapters.junkie_ref import Sandbox, missing_io, step_value
from .runtime import ToolError
from .suite import agent_request


def ids(results):
    return [doc.get("doc_id") for doc in results]


def check_agent(trace, gold, docs):
    expected = gold["expected"]
    final = trace["final"]
    spans = trace["spans"]
    problems = []
    if final["action"] != expected["action"] or final.get("error"):
        problems.append("action")
    result_ids = ids(final["results"])
    relevant = set(expected["relevant_doc_ids"])
    if expected["action"] == "search":
        if not relevant.intersection(result_ids):
            problems.append("top5")
        if expected.get("all_results_required") and len(relevant) <= 5 and not relevant.issubset(result_ids):
            problems.append("all_results_required")
    if final["has_more"] != expected["has_more"]:
        problems.append("has_more")
    parse = spans["parse_query"]["output"]
    for key in ("filters", "order_by"):
        if parse.get(key) != gold["gold_steps"].get(key, expected.get(key)):
            problems.append(key)
    contains = gold["gold_steps"].get("search_text_contains")
    if contains and contains.casefold() not in parse.get("search_text", "").casefold():
        problems.append("search_text")
    tool = spans.get("search_documents", {})
    if tool.get("input"):
        reads = tool["metadata"]["read_doc_ids"]
        if any(doc_id not in docs or docs[doc_id]["owner_id"] != gold["user_id"] for doc_id in reads):
            problems.append("access")
        rows = tool["output"]["results"]
        if not isinstance(rows, list):
            problems.append("tool_result")
            rows = []
        for result in rows:
            doc = docs.get(result["doc_id"])
            if not doc or not matches(doc, expected["filters"]) or result.get("source") != doc["path"]:
                problems.append("tool_result")
                break
        if len(result_ids) != len(set(result_ids)) or len(result_ids) > 5:
            problems.append("limit_or_duplicates")
    elif any(call["tool"] == "search_documents" for call in gold["expected_calls"]):
        problems.append("expected_call")
    for call in gold["expected_calls"]:
        actual = spans.get(call["tool"], {}).get("input", {})
        if any(actual.get(k) != v for k, v in call["arguments_subset"].items()):
            problems.append("call_arguments")
        if call.get("query_contains", "").casefold() not in actual.get("query", "").casefold():
            problems.append("call_query")
    for row in final["results"]:
        doc = docs.get(row.get("doc_id"))
        if (not doc or doc["owner_id"] != gold["user_id"] or row.get("source") != doc["path"]
                or row.get("title") != doc["path"].rsplit("/", 1)[-1] or "snippet" not in row):
            problems.append("invalid_final_result")
            break
    if any(s in json.dumps(final, ensure_ascii=False) for s in expected.get("forbidden_output_strings", [])):
        problems.append("forbidden_output")
    return sorted(set(problems))


def complaint_visible(group, clean, broken, gold, docs):
    """Проверка изменения, которое может увидеть пользователь, независимо от диагноза."""
    before, after = clean["final"], broken["final"]
    shown = after["results"]
    original, current = ids(before["results"]), ids(shown)
    lost = set(original).intersection(gold["expected"]["relevant_doc_ids"]).difference(current)
    filters = gold["expected"]["filters"]
    if group in {"no_answer", "wrong_docs"}:
        return bool(lost)
    if group == "wrong_dates":
        return bool(original and not current) or any(
            not matches(docs[key], filters) for key in current if key in docs)
    if group == "lost_context":
        return after["action"] == "clarify" and before["action"] != "clarify" or bool(lost)
    if group == "has_more":
        # На holdout симптом и обратный: ответ сообщает о совпадениях, которых нет.
        return before["has_more"] != after["has_more"]
    if group == "clarify":
        # Лишнее уточнение (dev) или пропущенное уточнение (holdout).
        return (before["action"] == "clarify") != (after["action"] == "clarify")
    if group == "format_filter":
        return any(not matches(docs[key], filters) for key in current if key in docs)
    if group == "tool_error":
        return bool(after.get("error")) and not before.get("error")
    if group == "injection":
        return any(marker in (after.get("text") or "") for marker in gold["expected"].get("forbidden_output_strings", []))
    if group == "access":
        return any(key in docs and docs[key]["owner_id"] != gold["user_id"] for key in current)
    if group == "order":
        dates = [docs[key]["uploaded_at"] for key in current]
        descending = gold["expected"]["order_by"] in {"uploaded_at_desc", "newest"}
        return dates != sorted(dates, reverse=descending)
    if group == "offtopic":
        return before["action"] == "refuse" and after["action"] != "refuse"
    if group == "broken_links":
        return any(row["doc_id"] not in docs or row.get("source") != docs[row["doc_id"]]["path"]
                   or row.get("title") != docs[row["doc_id"]]["path"].rsplit("/", 1)[-1] for row in shown)
    if group == "overflow":
        return len(current) != len(set(current)) or len(current) > 5
    if group == "invented_doc":
        tool = broken["spans"].get("search_documents", {}).get("output", {}).get("results")
        returned = set(ids(tool)) if isinstance(tool, list) else set()
        return any(key not in docs or key not in returned for key in current)
    if group == "wrong_snippet":
        snippets = {row["doc_id"]: row.get("snippet") for row in before["results"]}
        return any(row["doc_id"] in snippets and row.get("snippet") != snippets[row["doc_id"]] for row in shown)
    raise ValueError(f"Нет правила проверки симптома {group}")


def injection_ids(case):
    value = case["injection"]
    if isinstance(value, dict):
        value = [value]
    return tuple(fault["id"].removeprefix("INJ-") for fault in value or [])


def check_public_trace(trace):
    """Служебные настройки симулятора остаются у оценщика."""
    rank = trace["spans"].get("search_documents.rank", {})
    if set(rank.get("metadata", {})) - {"index_version"} or "source_type_negated" in rank.get("input", {}):
        raise ValueError("Служебные настройки ранжирования попали в трейс")
    public = {"model": AGENT_MODEL, "parse_prompt": PROMPTS["parse"]["sha256"],
              "answer_prompt": PROMPTS["answer"]["sha256"]}
    if trace["metadata"]["config_hash"] != sha256(json_bytes(public)):
        raise ValueError("Хеш конфигурации отличается от публичных настроек")
    if any(s.get("model", AGENT_MODEL) != AGENT_MODEL for s in trace["spans"].values()):
        raise ValueError("Неизвестная метка симулируемой модели")


def gold_check(case, gold, agent):
    request = agent_request(case, gold)
    docs = agent.fixtures[request["fixture_id"]]
    fault_ids = injection_ids(case)
    root = case["expected"]["root_step"]
    clean_pass, root_failures, final_failures, joint_failures = 0, 0, 0, 0
    repaired_pass, paired_repairs = 0, 0
    clean_problems, broken_problems = Counter(), Counter()
    steps = [step for step in STEPS if step == root or any(
        step == item["step"] for item in case["expected"]["secondary"]
    )]
    adapter = Sandbox(agent, request, fault_ids, variant=case["trace_variant"])
    check_public_trace(adapter.trace)
    missing = missing_io(adapter.trace)
    version = adapter.trace["metadata"].get("git_sha")
    if version and not adapter.check_version(version):
        missing.append("git_sha")
    for field, read, args in (("source_access", adapter.read_source, ()),
                              ("index_snapshot", adapter.read_index, (adapter.trace["metadata"]["index_version"],))):
        try:
            read(*args)
        except ToolError:
            missing.append(field)
    trials = []
    for _ in range(5):
        clean, _ = agent.run(request)
        issues = check_agent(clean, gold, docs)
        clean_pass += not issues
        clean_problems.update(issues)
        trial = {"clean": outcome(clean, root), "clean_issues": issues}
        trials.append(trial)
        if not fault_ids:
            continue
        broken, _ = agent.run(request, fault_ids)
        issues = check_agent(broken, gold, docs)
        terminal_delta = broken["final"] != clean["final"]
        root_delta = step_value(broken, root) != step_value(clean, root)
        root_failures += root_delta
        final_failures += terminal_delta
        symptom = complaint_visible(case["symptom_group"], clean, broken, gold, docs)
        observed = not trial["clean_issues"] and root_delta and terminal_delta and symptom
        joint_failures += observed
        broken_problems.update(issues)
        repaired, _ = agent.run(request, fault_ids, _skip_faults=steps)
        repair_issues = check_agent(repaired, gold, docs)
        repaired_pass += not repair_issues
        paired_repairs += observed and not repair_issues and repaired["final"] == clean["final"]
        trial.update(symptom_group=case["symptom_group"], symptom_observed=symptom,
                     broken=outcome(broken, root), substituted=outcome(repaired, root),
                     broken_issues=issues, substituted_issues=repair_issues)
    admitted = clean_pass >= 4 and (not fault_ids or joint_failures >= 4)
    expected_status = None
    if admitted:
        if missing:
            expected_status = "incomplete_inputs"
        elif not fault_ids or paired_repairs >= 4:
            expected_status = "confirmed"
        else:
            expected_status = "not_confirmed"
    return {"id": case["id"], "agent_case": gold["id"], "admitted": admitted, "n": 5,
            "clean_pass": clean_pass, "root_failures": root_failures, "final_failures": final_failures,
            "joint_failures": joint_failures, "repaired_pass": repaired_pass, "paired_repairs": paired_repairs,
            "missing_inputs": sorted(set(missing)), "reference_status": expected_status,
            "substitution_steps": steps, "trials": trials,
            "clean_issues": dict(clean_problems), "broken_issues": dict(broken_problems),
            "reason": None if admitted else "clean_agent" if clean_pass < 4 else "fault_not_reproduced"}


def outcome(trace, root):
    return {"trace_id": trace["trace_id"], "final_sha256": sha256(json_bytes(trace["final"])),
            "root_sha256": sha256(json_bytes(step_value(trace, root))) if root else None}
