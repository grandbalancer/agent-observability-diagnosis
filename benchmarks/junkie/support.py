"""Проверить попадание ключевых понятий в сами документы."""

from itertools import combinations

from .content import WINDOW, nearest


def term_groups(engine, concepts, user):
    docs = [doc for doc in engine.archive.documents.values() if doc["owner_id"] == user and doc["searchable"]]
    groups = []
    for group in concepts:
        variants = [engine.tokenize(value) for value in group]
        matches = {}
        for doc in docs:
            hits = [p for p in variants if p and set(p) <= doc["terms"].keys()]
            if hits:
                matches[doc["doc_id"]] = hits
        if matches:
            groups.append(matches)
    return sorted(groups, key=len)


def passage(engine, groups, doc_id):
    """Два разных понятия в одном окне. Одно из них самое редкое в архиве."""
    if doc_id not in groups[0]:
        return
    found = [group[doc_id] for group in groups if doc_id in group]
    if len(found) < 2:
        return
    tokens = engine.tokenize(engine.archive.documents[doc_id]["text"])
    for size in range(len(found), 1, -1):
        for others in combinations(found[1:], size - 1):
            part = [found[0], *others]
            pair = nearest(tokens, part)
            if not pair or not 0 < pair[0] < WINDOW:
                continue
            gap, start = pair
            words = tokens[start:start + WINDOW]
            hits = []
            for group in part:
                hit = next((" ".join(p) for p in group
                            if any(words[i:i + len(p)] == p for i in range(len(words)))), None)
                if hit and hit not in hits:
                    hits.append(hit)
            if len(hits) == size:
                return dict(candidate=doc_id, terms=hits, offset=start, gap=gap)


def compare_pages(trace, engine, report):
    intent = report["plan"].get("intent", {})
    concepts = intent.get("concepts", [])
    parsed = trace["spans"].get("parse_query", {}).get("output", {})
    filters = parsed.get("filters", {})
    if (not 2 <= len(concepts) <= 3 or intent.get("task") not in {"topic", "instructions", "artifact"}
            or parsed.get("action") != "search" or parsed.get("open_first") or "filename" in filters
            or report["target"] or trace["session"]["context"]):
        return
    findings = report["findings"]
    if any(f["status"] == "probable" and f["step"] != "search_documents.rank" for f in findings):
        return
    groups = term_groups(engine, concepts, trace["metadata"]["user_id"])
    if len(groups) < 2:
        return
    page = report["before"]["result_doc_ids"]
    rare = groups[0]
    for item in findings:
        evidence = item["evidence"]
        if "new_logit" in evidence:
            if any(i in rare for i in page) and evidence["candidate"] not in rare:
                item["status"] = "unresolved"
                item["reason"] += " В исходной выдаче есть самое редкое понятие запроса, у нового кандидата его нет."
            return
    if any(passage(engine, groups, doc_id) for doc_id in page):
        return
    trials = report["trials"]
    mixed = next((t for t in trials if t["kind"] == "mixed" and t["after"]), None)
    options = [mixed] if mixed else []
    if "doc_type" in filters:
        # Тип присваивает индексатор. Ограничения по владельцу, формату и дате сохраняем.
        change = {"filters": {k: v for k, v in filters.items() if k != "doc_type"}}
        if not any(t.get("change") == change for t in trials):
            trial = dict(kind="without_type", change=change, after=engine.run(trace, change))
            trials.append(trial)
            options.append(trial)
    # Для предложения по тексту требуется конкретный фрагмент в изменённой выдаче.
    report["recommendation"] = None
    for trial in options:
        candidates = [i for i in trial["after"]["result_doc_ids"] if i not in page]
        hits = [h for i in candidates if (h := passage(engine, groups, i))]
        if len(hits) != 1:
            continue
        evidence = hits[0]
        candidate = evidence["candidate"]
        if trial["kind"] == "without_type":
            step = "metadata"
            reason = f"Фильтр по типу документа исключил {candidate}. Без этого фильтра файл попал в выдачу."
            check = "Сверить тип файла в индексе с условием пользователя и правилами разметки."
        else:
            step = "search_documents.rank"
            reason = f"После добавления перевода в выдаче появился {candidate} с фрагментом по теме запроса."
            check = "Сверить найденный фрагмент с запросом и проверить расширение поиска на соседних примерах."
        report["recommendation"] = trial["kind"]
        findings[:] = [f for f in findings if f["step"] != "search_documents.rank"]
        findings.append(dict(step=step, status="probable", reason=reason, evidence=evidence, next=check))
        return
