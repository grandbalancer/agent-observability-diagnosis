"""Проверки того, что было доступно агенту при выборе файла."""

import re
from pathlib import Path

# Для буквенно-цифровых кодов допускаем простую транслитерацию.
LATIN = str.maketrans("абвгдезиклмнопрстуфы", "abvgdeziklmnoprstufy")


def history_match(session, engine, ids, names):
    turns = session["context"]
    if not turns or turns[-1]["role"] != "assistant":
        return
    previous = turns[-1].get("result_doc_ids", [])
    words = set(engine.tokenize(turns[-1]["content"])) & set(engine.tokenize(session["query"]))
    terms = [word for word in words if len(word) >= 4]
    if len(terms) != 1:
        return
    word = terms[0]
    candidates = [i for i in ids if i in previous]
    matches = [i for i in candidates if word in engine.archive.documents[i]["terms"]]
    if len(matches) == 1 and all(word not in names[i] for i in ids):
        others = [i for i in ids if i not in previous and word in engine.archive.documents[i]["terms"]]
        return {
            "step": "build_answer_prompt", "status": "probable",
            "reason": f"Среди повторно найденных файлов слово «{word}» нашлось только в {matches[0]}. "
                      "В названиях его нет. На выбор передали названия без истории и текста.",
            "next": "Повторить выбор с предыдущим ответом и фрагментами тех же файлов.",
            "evidence": {"term": word, "previous_candidates": candidates, "matches": matches, "outside_history": others},
            "change": {"choose": matches[0]},
        }


def missing_versions(engine, ids, alternatives, terms):
    codes = {w.translate(LATIN) for w in terms if re.fullmatch(r"[a-zа-я]+\d+", w)}
    for variant in alternatives:
        for code in engine.tokenize(variant["query"]):
            if code.translate(LATIN) not in codes:
                continue
            if any(code in engine.archive.documents[i]["terms"] for i in ids):
                continue
            versions = []
            for doc_id in variant["ids"]:
                name = Path(engine.archive.documents[doc_id]["path"]).stem
                if code in engine.tokenize(name):
                    versions.append(doc_id)
            if len(versions) >= 2:
                return {
                    "step": "search_documents.rank", "status": "probable",
                    "reason": f"Среди кандидатов для выбора нет файлов с кодом «{code}». "
                              "После переформулировки нашлось несколько файлов с этим кодом в имени.",
                    "next": "Проверить соответствие кода запросу и повторить выбор на новом списке.",
                    "evidence": {"kind": variant["kind"], "code": code, "versions": versions,
                                 "original_candidates": ids},
                }


def choice_finding(trace, engine, before, alternatives):
    if not before or not before["attempts"]:
        return
    session = trace["session"]
    ids = before["attempts"][-1]["ids"]
    if len(ids) < 2:
        return
    choice = trace["spans"].get("choose", {})
    decision = choice.get("output", {})
    inputs = choice.get("input", {})
    names = {c["doc_id"]: set(engine.tokenize(c.get("title", "") + " " + c.get("filename", "")))
             for c in inputs.get("candidates", [])}
    if choice and list(names) != ids:
        return
    docs = engine.archive.documents
    terms = set(engine.tokenize(session["query"]))
    if decision.get("action") == "no_result":
        if not inputs.get("context"):
            match = history_match(session, engine, ids, names)
            if match:
                return match
        return missing_versions(engine, ids, alternatives, terms)

    if session["context"]:
        return
    if decision.get("action") == "open":
        for word in sorted(terms):
            visible = [i for i in ids if word in names[i]]
            tagged = [i for i in ids if word in engine.tokenize(" ".join(docs[i].get("tags", [])))]
            if visible == [decision["doc_id"]] and len(tagged) > 1 and decision["doc_id"] in tagged:
                return {
                    "step": "build_answer_prompt", "status": "unresolved",
                    "reason": f"В названиях «{word}» встречается только у открытого файла. "
                              "В индексе этот тег есть у нескольких кандидатов.",
                    "next": "Сравнить назначение файлов и проверить, нужно ли уточнить задачу перед открытием.",
                    "evidence": {"term": word, "visible": visible, "tagged": tagged},
                }
    if not choice and before["action"] == "search" and len(terms) >= 2:
        topics = {i: docs[i]["topic"] for i in ids if terms <= docs[i]["terms"].keys()}
        if len(set(topics.values())) > 1:
            return {
                "step": "parse_query", "status": "unresolved",
                "reason": "Все слова запроса встретились в документах разных тематик. Агент вернул список.",
                "next": "Проверить, определён ли объект запроса и полезен ли уточняющий вопрос.",
                "evidence": {"topics": topics, "terms": sorted(terms)},
            }
