"""Проверка извлечения текста PDF на локальном индексе."""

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


def index_finding(trace, engine, before, plan):
    if not before or not before["attempts"] or not plan or not plan.get("terms"):
        return None
    args = trace["spans"]["parse_query"]["output"]
    if args.get("open_first") or args.get("filters", {}).get("filename"):
        return None
    docs = [d for d in engine.archive.documents.values()
            if d["owner_id"] == trace["metadata"]["user_id"] and d["searchable"]
            and d["doc_id"] not in before["result_doc_ids"] and engine.matches(d, args.get("filters", {}))]
    translations = set(plan["terms"].values()) - {args["query"]}
    return pdf_finding(trace, engine, docs, translations)
