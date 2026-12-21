"""Проверки исходного запроса и отдельных переходов в Junkie."""

import re
from datetime import date
from pathlib import Path

from benchmarks.harness.adapters.junkie_reference import stated_filters
from benchmarks.harness.common import AGENT_EVAL, jsonl

DOCUMENTS = jsonl(AGENT_EVAL / "documents.jsonl")
# Остаток запроса должен описывать только перечисление файлов по свойствам.
LIST_WORDS = set("все мои мой мне из файлов файлы файл в формате формата только найти найди покажи список загруженные сохраненные сохранённых сохранённые ссылки ссылок без".split())


def expectation(trace, engine, expected_doc):
    query = trace["session"]["query"]
    meta = trace["metadata"]
    docs = [d for d in DOCUMENTS if d["owner_id"] == meta["user_id"] and d["searchable"]]
    if expected_doc:
        if not any(d["doc_id"] == expected_doc for d in docs):
            raise ValueError("Указанный файл недоступен в этом архиве")
        return {"basis": "complaint", "ids": [expected_doc]}
    named = []
    for doc in docs:
        name = Path(doc["path"]).name
        short = re.sub(r"^\d{3}_", "", name)
        for token in (doc["doc_id"], name, short):
            if re.search(r"(?<![\w.-])" + re.escape(token) + r"(?![\w-])", query, re.I):
                named.append(doc["doc_id"])
                break
    if len(named) == 1 and not re.search(r"\b(не|кроме|без|вместо|not|except)\b", query, re.I):
        return {"basis": "name", "ids": named}

    choice = trace["spans"].get("choose", {})
    options = choice.get("input", {}).get("candidates", [])
    if options and trace["final"]["action"] == "no_result":
        previous = next((t.get("result_doc_ids", []) for t in reversed(trace["session"]["context"])
                         if t["role"] == "assistant"), [])
        terms = {word for word in engine.tokenize(query) if len(word) >= 4}
        titles = {w for c in options for w in engine.tokenize(c.get("title", "") + " " + c.get("filename", ""))}
        hits = [c["doc_id"] for c in options if terms & engine.archive.documents[c["doc_id"]]["terms"].keys()]
        if len(terms) == 1 and not terms & titles and len(hits) == 1 and hits[0] in previous:
            return {"basis": "history", "ids": hits, "term": next(iter(terms))}

    filters = stated_filters(query, meta["now"])
    words = set(re.findall(r"\w+", query.lower()))
    if not filters or trace["session"]["context"] or "uploaded_at" in filters:
        return
    if "source_type" not in filters and words.intersection({"ссылки", "ссылок", "без"}):
        return
    if words - LIST_WORDS - {filters.get("format")}:
        return
    ids = [d["doc_id"] for d in docs if all(d.get(k) == v for k, v in filters.items())]
    return {"basis": "filters", "ids": ids, "filters": filters}


def selected_file(trace, target, filters):
    if not target or target["basis"] not in ("name", "complaint", "history"):
        return
    doc_id = target["ids"][0]
    if doc_id in trace["final"]["result_doc_ids"]:
        return
    choice = trace["spans"].get("choose", {})
    options = choice.get("input", {}).get("candidates", [])
    if (choice.get("output", {}).get("action") in ("open", "no_result")
            and doc_id in {c["doc_id"] for c in options}):
        return "selection", {"choose": doc_id}
    if target["basis"] == "name":
        path = next(d["path"] for d in DOCUMENTS if d["doc_id"] == doc_id)
        name = Path(path).name
        if filters.get("filename") not in (None, name, re.sub(r"^\d{3}_", "", name)):
            return "filename", {"filters": filters | {"filename": name}}


def date_change(trace, query, filters):
    interval = filters.get("uploaded_at", {})
    if (trace["final"]["action"] == "no_result" and interval and not trace["session"]["context"]
            and not re.search(r"\b\d{4}\b", query) and re.search(r"\b\d{1,2}\s+[а-я]+", query.lower())):
        try:
            year = date.fromisoformat(trace["metadata"]["now"][:10]).year
            shifted = {k: date.fromisoformat(v).replace(year=year).isoformat() for k, v in interval.items()}
            if shifted != interval:
                return "year", {"filters": filters | {"uploaded_at": shifted}}
        except ValueError:
            return None


def change_for(trace, target, proposal):
    plan = trace["spans"].get("parse_query", {}).get("output", {})
    if plan.get("action") != "search":
        return
    query = trace["session"]["query"]
    filters = plan.get("filters", {})
    selection = selected_file(trace, target, filters)
    if selection:
        return selection
    explicit = stated_filters(query, trace["metadata"]["now"])
    formats = set(re.findall(r"(?<![\w.])(?:pdf|docx|pptx|md|txt|html|tex)(?![\w.])", query.casefold()))
    if re.search(r"\b(не|кроме|вместо|not|except)\b", query, re.I):
        explicit.pop("format", None)
    elif len(formats) == 1:
        explicit["format"] = formats.pop()
    for key, value in explicit.items():
        if filters.get(key) != value:
            return "explicit", {"filters": filters | {key: value}}
    if target and target["basis"] == "filters" and plan.get("query") and filters == explicit:
        return "duplicate", {"query": ""}
    if (target and target["basis"] in ("name", "complaint") and not trace["session"]["context"]
            and target["ids"][0] not in trace["final"]["result_doc_ids"]):
        doc = next(d for d in DOCUMENTS if d["doc_id"] == target["ids"][0])
        for key in ("format", "source_type"):
            if key in filters and key not in explicit and doc[key] != filters[key]:
                return "extra_filter", {"filters": {k: v for k, v in filters.items() if k != key}}
    shift = date_change(trace, query, filters)
    if shift:
        return shift
    if not proposal:
        return
    value = proposal.value.strip()
    if proposal.check == "query" and value != plan.get("query") and len(value) <= 256:
        return "model", {"query": value}
    if proposal.check == "drop_filter" and value in filters and value not in explicit:
        return "model", {"filters": {k: v for k, v in filters.items() if k != value}}


def inspect_steps(trace, replay):
    verdicts = {name: "unverified" for name in trace["spans"]}
    checks = []
    searches = [i for i, c in enumerate(trace["calls"]) if c["name"] == "search_documents"]
    plan = trace["spans"].get("parse_query", {}).get("output", {})
    if plan.get("action") == "search" and searches:
        args = trace["calls"][searches[0]]["arguments"]
        same = all(args.get(k, default) == plan.get(k, default)
                   for k, default in (("query", None), ("filters", {}), ("order_by", "relevance")))
        checks.append(("Передача параметров в первый поиск", same, f"/calls/{searches[0]}/arguments"))
    if replay and replay["attempts"]:
        checks.append(("Воспроизводимость вызовов поиска и итога", True, "/final"))
    choice = trace["spans"].get("choose", {})
    options = choice.get("input", {}).get("candidates")
    candidates = trace["calls"][searches[-1]].get("output", {}).get("result_doc_ids") if searches else None
    if replay and replay["attempts"]:
        candidates = replay["attempts"][-1]["ids"]
    if options is not None and candidates is not None:
        same = [item["doc_id"] for item in options] == candidates
        checks.append(("Передача списка на выбор", same, "/spans/choose/input/candidates"))
    decision = choice.get("output", {})
    if options is not None and decision.get("action") == "open":
        valid = decision.get("doc_id") in {d["doc_id"] for d in options}
        checks.append(("Открытие файла из списка", valid, "/spans/choose/output"))
        if not valid:
            verdicts["choose"] = "fail"
    if decision.get("action") in {"clarify", "no_result"}:
        same = trace["final"]["action"] == decision["action"]
        checks.append(("Передача решения в ответ", same, "/final/action"))
    if trace["calls"] and trace["calls"][-1]["status"] == "error":
        verdicts[trace["calls"][-1]["name"]] = "fail"
    return verdicts, checks
