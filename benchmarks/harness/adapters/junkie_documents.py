"""Локальная сверка с файлами из проверенного снимка корпуса."""

import re
from collections import Counter
from difflib import get_close_matches

from ..common import filename, sha256
from ..corpus import compact, words


def valid_doc_ids(rows):
    return isinstance(rows, list) and all(
        isinstance(row, dict) and isinstance(row.get("doc_id"), str) for row in rows)


def result_ids(rows):
    return [row["doc_id"] for row in rows] if valid_doc_ids(rows) else []


def digest(text):
    return sha256(compact(text).encode("utf-8"))


def check_excerpt(pages, text):
    quote = compact(text)
    result = {"sha256": digest(text), "pages": len(pages), "page": None}
    for number, page in enumerate(pages, 1):
        if quote and quote in compact(page):
            result["page"] = number
            break
    return result


def unmatched_excerpt(document, row):
    check = document.get("excerpt")
    text = row.get("snippet")
    return bool(check and check["page"] is None and isinstance(text, str) and text.strip()
                and check["sha256"] == digest(text))


def search_words(corpus, docs, query):
    """Совпадения считаем только по доступным пользователю документам."""
    terms = {word for word in words(query) if len(word) >= 3}
    vocabulary = {key: corpus.terms[doc["path"]]["semantic"] for key, doc in docs.items()}
    matches = {key: terms.intersection(counts) for key, counts in vocabulary.items()}
    # Если в архиве нет такого написания, проверяем один близкий вариант в найденных файлах.
    absent = terms.difference(*matches.values())
    corrected = {}
    for term in sorted(absent):
        if len(term) < 6:
            continue
        for key, hits in matches.items():
            if hits:
                options = [w for w in vocabulary[key] if w.startswith(term[:2]) and abs(len(w) - len(term)) <= 1]
                variants = get_close_matches(term, options, n=1, cutoff=0.9)
                if variants:
                    corrected.setdefault(key, {})[term] = variants[0]
                    hits.add(term)
    return matches, corrected


def inspect_source(corpus, trace, source):
    tool = trace["spans"].get("search_documents", {})
    query = trace["session"]["query"]
    if not tool.get("input") or len(query) > 1000:
        return source
    user = trace["metadata"]["user_id"]
    own = {k: d for k, d in source.items() if d["owner_id"] == user and d["searchable"]
           and d["path"] in corpus.pages}
    matches, corrected = search_words(corpus, own, query)
    counts = Counter(word for hits in matches.values() for word in hits)
    verified = dict(source)
    for key, hits in matches.items():
        if hits:
            verified[key] = own[key] | {"query_hits": {word: counts[word] for word in sorted(hits)},
                                        "similar": corrected.get(key, {})}
    results = (tool.get("output") or {}).get("results")
    if valid_doc_ids(results):
        for row in results:
            key, snippet = row["doc_id"], row.get("snippet")
            if key in own and isinstance(snippet, str) and snippet.strip():
                pages = corpus.pages[own[key]["path"]]
                if any(page.strip() for page in pages):
                    verified[key] = verified[key] | {"excerpt": check_excerpt(pages, snippet)}
    return verified


def content_candidate(trace, docs):
    """Одна редкая лексема без второго совпадения ещё не задаёт цель поиска."""
    query = trace["session"]["query"]
    if trace["session"]["context"] or len(query) > 1000:
        return None
    if re.search(r"\b(?:кроме|исключ\w*|без|не|except|exclude|without|not)\b", query.casefold()):
        return None
    hits = {k: d["query_hits"] for k, d in docs.items() if d.get("query_hits")}
    candidates = [k for k, found in hits.items() if len(found) >= 2 and 1 in found.values()]
    if len(candidates) == 1:
        return candidates[0]
    return None


def title_and_text(trace, docs):
    """Название и текст независимо указывают на один файл."""
    key = content_candidate(trace, docs)
    if not key:
        return None
    doc = docs[key]
    exact = doc["query_hits"].keys() - doc.get("similar", {}).keys()
    if len(exact) >= 2 and set(words(filename(doc["path"]))) & exact:
        return key
    return None


def lost_terms(fields, parsed, results, source):
    """Поиск по одному новому слову пропустил редкие слова исходного запроса."""
    if not results or fields.get("context") or parsed.get("selected_ids") or parsed.get("filters"):
        return None
    if len(fields["query"]) > 1000 or len(parsed.get("search_text") or "") > 500:
        return None
    query = set(words(fields["query"]))
    search = set(words(parsed.get("search_text") or ""))
    if len(query) < 2 or len(search) != 1 or query & search:
        return None
    shown = {row["doc_id"] for row in results}
    for key, doc in sorted(source.items()):
        exact = doc.get("query_hits", {}).keys() - doc.get("similar", {}).keys()
        if key not in shown and len(exact) >= 2 and any(doc["query_hits"][term] == 1 for term in exact):
            return key
    return None


def excluded_copy(document, indexed):
    """Индекс свёл файл с совпадениями к копии, которой нет в каталоге источника."""
    return (len(document.get("query_hits", {})) >= 2 and indexed and indexed.get("duplicate_of")
            and indexed["duplicate_of"] != document.get("duplicate_of"))
