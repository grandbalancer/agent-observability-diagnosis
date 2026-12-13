"""Сравниваем две выдачи с одинаковыми фильтрами и сортировкой."""

import re

from . import rank
from .content import WINDOW


def variants(trace, engine, plan):
    parsed = trace["spans"].get("parse_query", {}).get("output", {})
    query = parsed.get("query", "")
    terms = plan.get("terms")
    if not terms or not query or parsed.get("action") != "search":
        return []
    other = terms["en" if re.search("[а-яё]", query, re.I) else "ru"].strip()
    if not other or len(other) > 256 or set(engine.tokenize(other)) <= set(engine.tokenize(query)):
        return []
    results = []
    archive = engine.archive.clone()
    for kind, text in (("original", query), ("mixed", query + " " + other)):
        found = archive.search(text, parsed.get("filters", {}), parsed.get("order_by", "relevance"),
                               5, trace["metadata"]["user_id"])
        results.append({"kind": kind, "query": text, "ids": [c["doc_id"] for c in found["results"]],
                        "pairs": rank.pairs(trace, found["results"])})
    return results


def inputs(variants):
    return {rank.key(pair): pair for v in variants for pair in v["pairs"].values()}


def comparison(variants, scores):
    if not variants or not all(k in scores for k in inputs(variants)):
        return []
    return [{doc: scores[rank.key(pair)] for doc, pair in v["pairs"].items()} for v in variants]


def closest_words(tokens, words):
    prior = None
    gaps = []
    for offset, word in enumerate(tokens):
        if word in words:
            if prior and prior[0] != word:
                gaps.append(offset - prior[1])
            prior = word, offset
    return min(gaps, default=None)


def ranking_finding(engine, intent, variants, compared):
    if not compared or intent.get("task") in {"outside", "ambiguous", "open", None}:
        return
    base, expanded = compared
    fresh = {i: v for i, v in expanded.items() if i not in base}
    if not base or not fresh:
        return
    first = max(base, key=base.get)
    candidate = max(fresh, key=fresh.get)
    if fresh[candidate] <= base[first]:
        return
    doc = engine.archive.documents[candidate]
    original, mixed = (set(engine.tokenize(v["query"])) for v in variants)
    old_words = sorted(original.intersection(doc["terms"]))
    new_words = sorted((mixed - original).intersection(doc["terms"]))
    if not new_words:
        return
    hits = []
    for group in intent.get("concepts", []):
        matches = [word for word in group if (tokens := set(engine.tokenize(word))) and tokens <= doc["terms"].keys()]
        if matches:
            hits.append(matches[0])
    header = set(engine.tokenize(doc["title"] + " " + doc["description"]))
    header_hits = sorted(header.intersection(new_words))
    gap = closest_words(engine.tokenize(doc["text"]), set(new_words))
    strong = len(header_hits) >= 2 or gap is not None and gap < WINDOW
    caution = "" if strong else " В одном фрагменте не нашлось двух новых слов. Кандидат сомнительный."
    return {
        "status": "probable" if strong else "unresolved", "step": "search_documents.rank",
        "reason": f"В исходной пятёрке не было {candidate}. После расширения запроса он попал на "
                  f"место {variants[1]['ids'].index(candidate) + 1}. По оценке BGE его фрагмент "
                  f"ближе к вопросу, чем лучший из исходных ({first}).{caution}",
        "evidence": {"candidate": candidate, "old_best": first, "old_logit": base[first],
                     "new_logit": fresh[candidate], "old_terms": old_words, "new_terms": new_words,
                     "concepts": hits, "header_hits": header_hits, "gap": gap, "revision": rank.REVISION},
        "next": f"Проверить, решает ли {candidate} задачу пользователя. Сравнить смешанный поиск "
                "с исходным на соседних запросах до изменения ранжирования.",
    }
