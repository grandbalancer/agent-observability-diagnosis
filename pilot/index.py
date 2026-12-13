"""Проверка извлечения текста и структуры документов на локальном индексе."""

import re

from .settings import settings


def join_letters(doc):
    # Сначала проверяем частоты в индексе. Полный текст разбираем только при явном перекосе.
    tokens = doc["terms"]
    if sum(n for word, n in tokens.items() if len(word) == 1) < doc["length"] / 2:
        return None
    words = re.findall(r"[a-zа-яё]+", doc["text"], re.I)
    single = sum(len(w) == 1 for w in words)
    if single < settings.pdf_min_letters or single < settings.pdf_min_fraction * len(words):
        return None
    # В разорванном PDF буквы разделены одним пробелом, слова двумя.
    fixed = re.sub(r"(?<=\S) (?=\S)", "", doc["text"])
    return fixed, {"single_letters": single, "fragments": len(words)}


def pdf_finding(trace, engine, docs, translations):
    candidates = []
    for doc in docs:
        if doc["format"] != "pdf":
            continue
        repaired = join_letters(doc)
        if not repaired:
            continue
        fixed, counts = repaired
        terms = set(engine.tokenize(fixed))
        for query in translations:
            words = {w for w in engine.tokenize(query) if len(w) >= 3}
            if len(words) >= 2 and words <= terms and not words.intersection(doc["terms"]):
                candidates.append((doc["doc_id"], fixed, counts, query, sorted(words)))
    if len(candidates) != 1:
        return None

    doc_id, fixed, counts, query, words = candidates[0]
    change = {"query": query}
    repair = {doc_id: fixed}
    trials = []
    for kind, override, text in (("translation", change, None), ("pdf_repair", None, repair),
                                 ("pdf_repair_translation", change, repair)):
        after = engine.run(trace, override, repair=text)
        trials.append({"kind": kind, "change": override, "after": after})
    hits = [doc_id in trial["after"]["result_doc_ids"] for trial in trials]
    combined = hits == [False, False, True]
    reason = (f"В {doc_id} из {counts['fragments']} буквенных фрагментов "
              f"{counts['single_letters']} состоят из одной буквы. ")
    reason += ("Файл вернулся только после склейки букв и перевода запроса." if combined else
               "Контрольные запуски не показали, что для ответа нужны обе замены.")
    return {
        "step": "metadata", "status": "probable" if combined else "unresolved",
        "reason": reason, "next": "Проверить пробелы при извлечении текста PDF и поиск на языке документа.",
        "evidence": {"doc_id": doc_id, "recovered_terms": words, **counts},
        "trials": trials,
    }


def checklist_finding(trace, engine, docs, plan, before):
    query = plan["terms"].get(settings.checklist_language)
    suffix = settings.checklist_suffix.strip()
    if not query or not suffix:
        return None
    words = set(engine.tokenize(query))
    candidates = []
    for doc in docs:
        count = len(re.findall(r"^[ \t]*[-*+]\s+\[ \]\s+", doc["text"], re.M))
        if not count:
            continue
        if doc["doc_id"] in before["result_doc_ids"]:
            return None
        hits = words.intersection(doc["terms"])
        if not hits - settings.checklist_common:
            continue
        markers = [s for word in words - hits for s in settings.checklist_markers.get(word, [])]
        if not all(s in doc["text"] for s in markers):
            continue
        hits.update(markers)
        if len(hits) >= 2:
            candidates.append({"doc_id": doc["doc_id"], "unchecked": count, "matches": sorted(hits)})
    if len(candidates) != 1:
        return None

    candidate = candidates[0]
    doc_id = candidate["doc_id"]
    trials = []
    for kind, text in (("translation", query), ("checklist", query + " " + suffix)):
        change = {"query": text}
        trials.append({"kind": kind, "change": change, "after": engine.run(trace, change)})
    hits = [doc_id in trial["after"]["result_doc_ids"] for trial in trials]
    specific = hits == [False, True]
    reason = f"В {doc_id} есть признаки темы и незакрытые пункты списка ({candidate['unchecked']}). "
    reason += (f"Перевод не вернул файл. После добавления {suffix} файл попал в выдачу." if specific else
               "Влияние уточнения формата списка не установлено.")
    return {
        "step": "search_documents.rank", "status": "probable" if specific else "unresolved",
        "reason": reason, "next": "Проверить, какие из найденных пунктов относятся к запросу пользователя.",
        "evidence": candidate, "trials": trials,
    }


def index_finding(trace, engine, before, plan):
    if not before or not before["attempts"] or not plan or not plan.get("terms"):
        return None
    args = trace["spans"]["parse_query"]["output"]
    if args.get("open_first") or args.get("filters", {}).get("filename"):
        return None
    docs = [d for d in engine.archive.documents.values()
            if d["owner_id"] == trace["metadata"]["user_id"] and d["searchable"]
            and engine.matches(d, args.get("filters", {}))]
    if plan.get("intent", {}).get("task") == "checklist":
        return checklist_finding(trace, engine, docs, plan, before)
    missing = [d for d in docs if d["doc_id"] not in before["result_doc_ids"]]
    translations = set(plan["terms"].values()) - {args["query"]}
    return pdf_finding(trace, engine, missing, translations)
