"""Привязываем вывод к полям трейса и результату одной подстановки."""

from benchmarks.harness.common import json_bytes, sha256
from benchmarks.harness.evidence import resolve
from .checks import change_for, expectation, inspect_steps


def references(trace, checks):
    paths = ["/session/query", "/session/context", "/final", "/metadata"]
    for name in ("parse_query", "choose"):
        for field in ("input", "output"):
            if field in trace["spans"].get(name, {}):
                paths.append(f"/spans/{name}/{field}")
    for i, call in enumerate(trace["calls"]):
        paths.extend(f"/calls/{i}/{k}" for k in ("arguments", "status", "filename_fallback", "output") if k in call)
    paths.extend(item[2] for item in checks)
    return {path: sha256(json_bytes(resolve(trace, path))) for path in dict.fromkeys(paths)}


def observe(trace, before):
    choice = trace["spans"].get("choose", {})
    action = choice.get("output", {}).get("action")
    candidates = choice.get("input", {}).get("candidates")
    if action and candidates is not None:
        return f"На входе choose было {len(candidates)} кандидатов. Решение модели {action}."
    calls = trace["calls"]
    if calls and calls[-1]["status"] == "error":
        return f"Последний вызов {calls[-1]['name']} завершился ошибкой."
    if any(c.get("filename_fallback") for c in calls):
        return "После точного поиска агент повторил запрос по похожему имени."
    if trace["final"]["action"] != "no_result":
        return "Релевантность ответа по одному статусу вызова проверить нельзя."
    if not calls:
        return "В записи нет вызова поиска."
    saved = calls[-1].get("output", {})
    if before and before["attempts"] or "result_doc_ids" in saved:
        last = before["attempts"][-1] if before and before["attempts"] else saved
        if last.get("after_filters") == 0:
            return "После применения фильтров не осталось документов."
        if last.get("after_filters") and not last.get("ids", last.get("result_doc_ids")):
            return "Фильтры пропустили документы, но текстовый поиск дал пустую выдачу."
    return "Для разбора пустого ответа нужна выдача до выбора документа."


def outcome(before, after, target):
    if not after:
        return "untested"
    fields = ("result_doc_ids", "has_more", "action")
    if all(before[k] == after[k] for k in fields):
        return "unchanged"
    if target and target["ids"]:
        ids = set(target["ids"])
        if not ids.intersection(before["result_doc_ids"]) and ids.intersection(after["result_doc_ids"]):
            return "returned"
    return "changed"


def locate(trace, engine, before, target):
    if not target or len(target["ids"]) != 1:
        return
    doc_id = target["ids"][0]
    if doc_id in before["result_doc_ids"]:
        return "present"
    if not before["attempts"]:
        return "not_searched"
    attempt = before["attempts"][-1]
    if doc_id in attempt["ids"]:
        return "after_search"
    call = next(c for c in reversed(trace["calls"]) if c["name"] == "search_documents")
    args = call["arguments"]
    doc = engine.archive.documents[doc_id]
    if not engine.matches(doc, args.get("filters", {})):
        return "filtered"
    if attempt["filename_fallback"]:
        return "filename_fallback"
    terms = set(engine.tokenize(args["query"]))
    if terms and not terms.intersection(doc["terms"]):
        return "no_overlap"
    if attempt["has_more"]:
        return "below_limit"


def diagnose(trace, complaint="", engine=None, proposal=None, expected_doc=None):
    before = after = target = None
    missing = []
    if engine and trace["complete"]:
        try:
            before = engine.run(trace)
            target = expectation(trace, engine, expected_doc)
        except ValueError as exc:
            missing.append(str(exc))
    elif engine:
        missing.append("Нет признака полноты трейса")
    else:
        missing.append("Локальный повтор выключен")
    verdicts, checks = inspect_steps(trace, before)
    rule, change = change_for(trace, target, proposal) or (None, None)
    if expected_doc and not target:
        rule = change = None
    if before and change:
        try:
            after = engine.run(trace, change)
        except ValueError as exc:
            missing.append(str(exc))
    effect = outcome(before, after, target)
    step = None
    if rule == "selection" and effect == "returned" and target["basis"] != "history":
        step = "choose"
        verdicts[step] = "fail"
    elif rule in {"explicit", "duplicate", "extra_filter", "filename"}:
        verdicts["parse_query"] = "fail"
        if effect == "returned" or rule == "explicit" and effect == "changed":
            step = "parse_query"
    elif verdicts.get("choose") == "fail":
        step = "choose"
    elif trace["calls"] and trace["calls"][-1]["status"] == "error":
        step = trace["calls"][-1]["name"]
    # Результат вмешательства не доказывает причину решения стохастической модели.
    return {
        "complaint": complaint, "expected_doc": expected_doc,
        "location": locate(trace, engine, before, target) if before else None,
        "trace_id": trace["trace_id"], "status": "probable" if step else "unresolved",
        "root_step": step, "verdicts": verdicts, "checks": checks,
        "observation": observe(trace, before), "target": target,
        "rule": rule, "change": change, "before": before, "after": after, "effect": effect,
        "proposal": proposal.model_dump() if proposal else None,
        "missing": missing, "references": references(trace, checks),
    }
