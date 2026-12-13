"""Проверка, встречаются ли нужные понятия вместе в выдаче и в архиве владельца."""

# Диагностический размер фрагмента в токенах поискового индекса.
WINDOW = 128


def nearest(tokens, groups):
    """Минимальное расстояние между началами упоминаний всех понятий."""
    starts = {}
    for n, variants in enumerate(groups):
        for phrase in variants:
            starts.setdefault(phrase[0], []).append((n, phrase))
    last = {}
    best = None
    for pos, word in enumerate(tokens):
        for n, phrase in starts.get(word, ()):
            if tokens[pos : pos + len(phrase)] == phrase:
                last[n] = pos
        if word in starts and len(last) == len(groups):
            left = min(last.values())
            pair = (max(last.values()) - left, left)
            if best is None or pair < best:
                best = pair
    return best


def scan(docs, page, groups, engine):
    counts = [0] * len(groups)
    distances = {}
    supported_headers = []
    for i, doc in docs.items():
        hits = [any(all(w in doc["terms"] for w in phrase) for phrase in group) for group in groups]
        for n, hit in enumerate(hits):
            counts[n] += hit
        if i in page and sum(hits) >= 2:
            header = set(engine.tokenize(doc["title"] + " " + doc["description"]))
            if any(set(phrase) <= header for group in groups for phrase in group):
                supported_headers.append(i)
        if all(hits):
            closest = nearest(engine.tokenize(doc["text"]), groups)
            if closest:
                distances[i] = closest

    return counts, distances, supported_headers


def content_finding(trace, engine, before, intent):
    task = intent.get("task")
    if task not in {"artifact", "instructions", "outside"} or not before or before["action"] != "search":
        return
    plan = trace["spans"].get("parse_query", {}).get("output", {})
    if not plan.get("query") or plan.get("filters") or plan.get("open_first") or trace["session"]["context"]:
        return
    groups = []
    for variants in intent.get("concepts", []):
        phrases = [engine.tokenize(v) for v in variants]
        groups.append([p for p in phrases if p and all(len(w) > 1 for w in p)])
    if len(groups) < 2 or not all(groups):
        return

    # Не считаем обязательным понятие, которого нет в исходной формулировке.
    question = set(engine.tokenize(trace["session"]["query"]))
    # В формах на «ие» и «ия» индексатор иногда оставляет разную основу.
    for group in groups:
        for word in question:
            if word.endswith("и") and len(word) >= 6 and [word[:-1]] in group:
                group.append([word])
    if not all(any(set(phrase) <= question for phrase in group) for group in groups):
        return

    docs = {
        i: doc
        for i, doc in engine.archive.documents.items()
        if doc["owner_id"] == trace["metadata"]["user_id"] and doc["searchable"]
    }
    page = before["result_doc_ids"]
    if not page or not set(page) <= docs.keys():
        return

    counts, distances, supported_headers = scan(docs, page, groups, engine)
    missing = [intent["concepts"][n][0] for n, count in enumerate(counts) if not count]
    evidence = {
        "page": page,
        "has_more": before.get("has_more"),
        "documents": len(docs),
        "concepts": intent["concepts"],
        "document_counts": counts,
        "missing": missing,
        "window": WINDOW,
        "header_matches": supported_headers,
        "closest": {i: {"distance": delta, "offset": start} for i, (delta, start) in distances.items()},
    }
    close = [i for i, (delta, _) in distances.items() if delta < WINDOW]
    if task == "outside" and not close:
        return {
            "step": "parse_query",
            "status": "unresolved",
            "reason": "Запрос допускает внешнее действие. Агент запустил поиск по архиву.",
            "next": "Уточнить, искал ли пользователь файл или хотел заказать услугу.",
            "evidence": evidence,
        }

    if close:
        if task != "artifact" or any(
            i not in page or i in supported_headers or distances[i][1] < WINDOW for i in close
        ):
            return
        return {
            "step": "search_documents.rank",
            "status": "unresolved",
            "reason": "Ближайшие упоминания нужных понятий находятся в глубине текста. "
            "Упоминание документа ещё не подтверждает его наличие.",
            "next": "По смещению в тексте проверить, это сам документ или пример с его упоминанием.",
            "evidence": evidence,
        }
    if supported_headers:
        return
    if not missing and not distances:
        if task != "artifact":
            return
        return {
            "step": "search_documents.rank", "status": "unresolved",
            "reason": "Понятия из запроса встретились по отдельности. В одном тексте все сразу не нашлись.",
            "next": "Проверить, есть ли в архиве сам документ, и сверить варианты написания.",
            "evidence": evidence,
        }
    if missing:
        reason = "В индексе владельца нет совпадений для " + ", ".join(f"«{word}»" for word in missing) + "."
    else:
        gap = min(delta for delta, _ in distances.values())
        if gap < 2 * WINDOW:
            return
        reason = (
            f"Минимальное расстояние между упоминаниями нужных понятий в одном файле составляет {gap} токенов."
        )
    return {
        "step": "search_documents.rank",
        "status": "probable",
        "reason": reason + " Агент всё равно вернул файлы.",
        "next": "Сверить варианты слов и проверить, стоит ли отклонять выдачу без подтверждающего фрагмента.",
        "evidence": evidence,
    }
