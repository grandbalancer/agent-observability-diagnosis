"""Как добавленные слова меняют место документа в поиске Junkie."""

from pathlib import Path

from benchmarks.analysis.real_junkie import DOCUMENTS, SOURCE_HASH
from benchmarks.harness.common import jsonl, sha256, text_sha256

from .engine import Engine
from .prepare import COMMIT


def search_checks(engine, trace, facts) -> dict:
    meta = trace.get("metadata", {})
    pair = facts.get("comparison", [])
    if (not isinstance(engine, Engine) or not trace.get("complete") or meta.get("fixture_id") != "base"
            or meta.get("run_git_commit") != COMMIT or meta.get("git_sha") not in (None, COMMIT)
            or facts.get("root_step") != "search_documents.rank" or facts.get("replay_matched") is not True
            or len(trace.get("calls", [])) != 1 or len(pair) != 2):
        return {}

    call = trace["calls"][0]
    args = call["arguments"]
    plan = trace["spans"].get("parse_query", {}).get("output", {})
    before, after = pair
    original, expanded = before["input"], after["input"]
    candidate = after.get("focus")
    change = facts.get("change", {})
    if (call["name"] != "search_documents" or call["status"] != "ok" or call.get("filename_fallback")
            or plan.get("action") != "search" or plan.get("open_first") or "filename" in plan.get("filters", {})
            or plan.get("query") != original or plan.get("order_by", "relevance") != "relevance"
            or args != {"query": original, "filters": plan.get("filters", {}), "order_by": "relevance", "limit": 5}
            or not original or not expanded.startswith(original + " ") or not engine.tokenize(original)
            or call.get("output", {}).get("result_doc_ids", before["values"]) != before["values"]
            or change.get("fields") != {"query": expanded} or facts.get("original") != trace["final"]
            or not candidate or candidate in before["values"] or candidate not in after["values"]):
        return {}

    archive = engine.archive.clone()

    def search(query):
        found = archive.search(**(args | {"query": query}), user_id=meta["user_id"])
        return [card["doc_id"] for card in found["results"]]

    for page, result in ((before, trace["final"]), (after, change.get("after", {}))):
        ids = search(page["input"])
        if result.get("action") != "search" or ids != page["values"] or ids != result.get("result_doc_ids"):
            return {}

    # В full-02 BM25 даёт положительный балл при совпадении хотя бы одной основы.
    docs = [archive.documents[i] for i in archive.last_read_doc_ids]
    terms = [doc["terms"] for doc in docs if engine.matches(doc, args["filters"])]
    counts = archive.documents[candidate]["terms"]

    def evidence(page):
        words = set(engine.tokenize(page["input"]))
        return {"ids": page["values"], "positive": sum(not words.isdisjoint(doc) for doc in terms),
                "matches": {word: counts[word] for word in sorted(words.intersection(counts))}}

    added = expanded[len(original):].split()
    without = []
    for i, word in enumerate(added[:8]):
        query = " ".join([original, *added[:i], *added[i + 1:]])
        ids = search(query)
        without.append({"word": word, "rank": ids.index(candidate) + 1 if candidate in ids else None})
    return {"arguments": args, "candidate": candidate, "index_version": meta.get("index_version"),
            "after_filters": len(terms), "before": evidence(before), "after": evidence(after), "without": without}


def reproduction(checks, user_id):
    """Готовый пример для инженера с тем же индексом и правами на документы."""
    params = checks["arguments"]
    return f"""import os
from pathlib import Path
from benchmarks.junkie.engine import Engine

engine = Engine(Path(".venv/junkie"), Path(os.environ["JUNKIE_ZIP"]))
params = {params!r}
for query in (params["query"], {checks["query_after"]!r}):
    params["query"] = query
    page = engine.archive.search(user_id={user_id!r}, **params)
    print([doc["doc_id"] for doc in page["results"]])"""


def local_excerpt(engine, checks) -> dict:
    """Показать инженеру место в найденном файле. Цитата не меняет статус диагноза."""
    if not isinstance(engine, Engine) or not checks:
        return {}
    try:
        # search_checks уже сверил выдачу с учётом прав пользователя.
        candidate = checks["candidate"]
        if candidate not in checks["after"]["ids"] or candidate in checks["before"]["ids"]:
            return {}
        original = checks["arguments"]["query"]
        expanded = checks["query_after"]
        added = set(engine.tokenize(expanded)) - set(engine.tokenize(original))
        added = {word for word in added if len(word) >= 4}
        if not added or not expanded.startswith(original + " ") or text_sha256(DOCUMENTS) != SOURCE_HASH:
            return {}
        doc = engine.archive.documents[candidate]
        entry = next((row for row in jsonl(DOCUMENTS) if row["doc_id"] == candidate), None)
        if (not entry or not entry["searchable"] or
                any(doc[key] != entry[key] for key in ("path", "sha256", "owner_id", "searchable"))):
            return {}
        root = Path(engine.folder.name).resolve()
        path = root / entry["path"]
        if root != engine.archive.root or path.resolve() != path or sha256(path.read_bytes()) != entry["sha256"]:
            return {}
    except (OSError, KeyError, TypeError, ValueError):
        return {}

    try:
        units = engine.units(path)
    except Exception:
        # Парсеры PDF и офисных документов по-разному сообщают о повреждённых файлах.
        return {}
    title = {word for word in engine.tokenize(path.stem) if len(word) >= 4} - added
    quote = find_quote(units, engine.tokenize, added, title)
    return dict(quote, sha256=entry["sha256"]) if quote else {}


def find_quote(units, tokenize, added, title):
    """Ищем до трёх соседних строк на одной странице, в абзаце или на слайде."""
    best = (0, 0)
    shared_lines = set()
    result = {}
    for locator, text in units.items():
        lines = text.splitlines(keepends=True)
        tokens = [set(tokenize(line)) for line in lines]
        for start in range(len(lines)):
            words = set()
            for end in range(start, min(start + 3, len(lines))):
                words.update(tokens[end])
                hits = sum(any(word.startswith(term) for word in words) for term in added)
                score = (hits, len(words & title))
                if not hits or sum(score) < 2 or score < best:
                    continue
                quote = "".join(lines[start:end + 1]).strip()
                if len(quote) > 350:
                    continue
                # Равные по оценке окна должны указывать на одно и то же место.
                span = {(locator, i) for i in range(start, end + 1)}
                if score > best:
                    best = score
                    shared_lines = span
                else:
                    shared_lines &= span
                    if len(quote) >= len(result["quote"]):
                        continue
                result = {"quote": quote, "locator": locator}
    return result if shared_lines else {}
