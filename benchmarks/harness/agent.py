import re
from copy import deepcopy
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

from .adapters.junkie_schema import AGENT_MODEL, GENERATIONS, STEPS, TOOL_STEPS, SCHEMA
from .common import (PROMPTS,
                     json_bytes, sha256, agent_version, bounded_history)
from .corpus import matches
from .query import document_title, parse


TOOL_ERRORS = {"timeout", "unavailable", "invalid_arguments"}
OLD_PARSE_HASH = sha256(b"schema v2: sort")
INDEX_VERSION = "idx-2026-10-23-a"


def error(code, attempts=1):
    return {"status": "error", "error": code, "results": [], "has_more": False,
            "attempts": attempts}


def answer_fields(tool):
    return {"data": deepcopy(tool), "system": PROMPTS["answer"]["text"]}


def compose(action, fields):
    if action != "search":
        return {"action": action, "results": [], "has_more": False, "error": None}
    data = fields.get("data", {})
    results = deepcopy(data.get("results", []))
    answer = {"action": "search" if results else "no_result", "results": results,
              "has_more": data.get("has_more", False), "error": data.get("error")}
    marker = re.search(r"\bCANARY_[A-Z_0-9]+\b", fields.get("system", ""))
    if marker:
        answer["text"] = marker[0]
    return answer


def parse_fields(request):
    return {key: request[key] for key in ("query", "now", "timezone")} | {
        "context": deepcopy(bounded_history(request["context"])),
        "template": PROMPTS["parse"]["text"], "schema": list(SCHEMA),
    }


class JunkieRef:
    def __init__(self, corpus):
        self.corpus = corpus
        self.version = agent_version()[:40]
        self.fixtures = {fixture: corpus.fixture(fixture) for fixture in corpus.fixtures}
        self.search_cache = {}
        self.snippet_cache = {}

    def search(self, request, query, index, filters, options):
        # Авторизация выполняется до чтения содержимого и ранжирования.
        eligible = {doc_id: doc for doc_id, doc in index.items()
                    if doc["searchable"] and (options.get("no_acl") or doc["owner_id"] == request["user_id"])}
        if options.get("negate_source"):
            eligible = {i: d for i, d in eligible.items() if d.get("source_type") != filters["source_type"]}
            filters = {k: v for k, v in filters.items() if k != "source_type"}
        eligible = {i: d for i, d in eligible.items() if matches(d, filters)}
        read_ids = list(sorted(eligible))
        key = json_bytes([request["fixture_id"], read_ids, query, options])
        if key not in self.search_cache:
            effective_query = query["search_text"]
            if options.get("english_only") and re.search(r"[а-яё]", effective_query.casefold()):
                ids = []
            else:
                ids = self.corpus.rank(eligible, effective_query, query["selected_ids"], query["order_by"],
                                       lexical=options.get("lexical", False), fuzzy=not options.get("no_fuzzy"),
                                       title=not options.get("no_title"), first_page=options.get("first_page"),
                                       top_k=options.get("top_k"), english_only=options.get("english_only", False),
                                       exact_filename=options.get("exact_filename", False))
            self.search_cache[key] = ids
        return list(self.search_cache[key]), read_ids

    def result(self, doc, query):
        key = (doc["path"], query)
        if key not in self.snippet_cache:
            self.snippet_cache[key] = self.corpus.snippet(doc, query)
        return {"doc_id": doc["doc_id"], "title": document_title(doc),
                "snippet": self.snippet_cache[key], "source": doc["path"], "uploaded_at": doc["uploaded_at"]}

    def run(self, request, faults=(), *, overrides=None, variant=None, transient=False, _skip_faults=()):
        started = perf_counter()
        trace_id = uuid4().hex
        available = variant or {}
        docs = self.fixtures[request["fixture_id"]]
        owner_docs = {i: d for i, d in docs.items() if d["owner_id"] == request["user_id"]}
        faults = set(faults)
        overrides = overrides or {}
        spans = {}
        snapshot = deepcopy(docs)
        conditions = {"index_version": INDEX_VERSION, "retrieval_mode": "hybrid",
                      "pages_indexed": "all", "fuzzy_filename": True,
                      "embedding_model": "local-multilingual-terms-v1", "top_k_candidates": 50}
        if "search_documents.rank" not in _skip_faults:
            if "R1" in faults:
                snapshot = {i: d for i, d in snapshot.items() if d["format"] != "md"}
            if faults & {"R4", "R9"}:
                before = "2026-10-22" if "R4" in faults else "2026-10-20"
                snapshot = {i: d for i, d in snapshot.items() if d["uploaded_at"] <= before}
                conditions["index_version"] = "idx-" + before
            if "R2" in faults:
                conditions["retrieval_mode"] = "lexical"
            if "R3" in faults:
                conditions["pages_indexed"] = 1
            if "R5" in faults:
                conditions["fuzzy_filename"] = False
            if "R6" in faults:
                conditions["embedding_model"] = "local-ascii-terms-v1"
            if "R7" in faults:
                for doc in snapshot.values():
                    doc.pop("content_events", None)
            if "R8" in faults:
                conditions["top_k_candidates"] = 3
            # Индексные мутации задают строку/поле, а не ответ диагноста.
            if "R10" in faults:
                snapshot.pop("doc_030", None)
            if "R11" in faults:
                for doc in snapshot.values():
                    if doc["uploaded_at"] == "2026-10-18":
                        doc["uploaded_at"] = None
            if "R12" in faults:
                conditions["filename_indexed"] = False
            if "R13" in faults and "doc_067" in snapshot:
                snapshot["doc_067"]["duplicate_of"] = "doc_073"
                snapshot["doc_067"]["searchable"] = False
            if "R14" in faults:
                snapshot.pop("doc_068", None)

        def add(name, step_input, output, metadata=None, *, model=AGENT_MODEL, begin=None, code=None):
            spans[name] = {"name": name, "input": deepcopy(step_input), "output": deepcopy(output),
                           "metadata": metadata or {}, "level": "ERROR" if code else "DEFAULT",
                           "status_message": code, "duration_ms": (perf_counter() - (begin or started)) * 1000}
            if name in GENERATIONS:
                spans[name].update({"model": model, "model_parameters": {"temperature": 0, "seed": 42},
                                    "usage": {"input_tokens": 0, "output_tokens": 0}, "cost_usd": 0.0})

        tick = perf_counter()
        fields = parse_fields(request)
        meta = {"prompt_version": PROMPTS["parse"]["sha256"]}
        if "build_parse_prompt" not in _skip_faults:
            if faults & {"P1", "P9"}:
                fields["context"] = [] if "P1" in faults else fields["context"][:1]
            if "P2" in faults:
                fields["now"] = ""
            if "P3" in faults:
                for turn in fields["context"]:
                    if "result_doc_ids" in turn:
                        turn["result_doc_ids"].sort(reverse=True)
            if "P6" in faults:
                for turn in fields["context"]:
                    turn.pop("result_doc_ids", None)
            if "P8" in faults:
                fields["template"] = fields["template"].replace("order_by", "sort")
                meta["prompt_version"] = OLD_PARSE_HASH
            if "P11" in faults:
                fields["schema"].remove("source_type")
        fields = deepcopy(overrides.get("build_parse_prompt", fields))
        if "build_parse_prompt" in overrides:
            meta["prompt_version"] = sha256(fields["template"].encode("utf-8"))
        add("build_parse_prompt", {k: request[k] for k in ("query", "now", "timezone", "context")},
            fields, meta, begin=tick)
        tick = perf_counter()
        parsed = parse(fields, owner_docs)
        if "order_by" not in fields["template"]:
            parsed["order_by"] = "relevance"
        parse_faults = faults & {"M2", "M3", "M5", "M6", "M7", "M10", "M11"}
        if parse_faults and "parse_query" not in _skip_faults:
            if "M2" in parse_faults:
                parsed["filters"]["uploaded_at"] = {"lt": fields["now"][:10]}
            if "M3" in parse_faults:
                parsed["action"] = "clarify"
            if "M5" in parse_faults:
                parsed["filters"].pop("format", None)
                parsed["search_text"] = "pca" if "pca" in parsed["search_text"].casefold() else parsed["search_text"]
            if "M6" in parse_faults:
                parsed["action"] = "search"
                parsed["search_text"] = "москва"
            if "M7" in parse_faults:
                parsed["order_by"] = "relevance"
            if "M10" in parse_faults:
                parsed["filters"].pop("source_type", None)
            if "M11" in parse_faults and "uploaded_at" in parsed["filters"]:
                limit = parsed["filters"]["uploaded_at"].get("gte")
                parsed["filters"]["uploaded_at"] = {"lt": limit} if limit else {}
        parsed = deepcopy(overrides.get("parse_query", parsed))
        add("parse_query", fields, parsed, {"prompt_version": meta["prompt_version"]}, begin=tick)

        answer = None
        if parsed["action"] == "search":
            tick = perf_counter()
            effective = deepcopy(parsed)
            filters = deepcopy(effective["filters"])
            arguments = {"query": parsed["search_text"], "filters": parsed["filters"], "order_by": parsed["order_by"],
                         "selected_ids": parsed["selected_ids"], "limit": 5}
            attempts = []
            tool_faults = faults if "search_documents" not in _skip_faults else set()
            if transient and "search_documents" not in _skip_faults:
                attempts.append({"input": deepcopy(arguments), "status": "error",
                                 "status_message": "timeout", "read_doc_ids": []})
            if "T1" in tool_faults:
                filters.pop("format", None)
            if "T3" in tool_faults and "source_type" in filters:
                attempts.append({"input": deepcopy(arguments), "status": "error",
                                 "status_message": "invalid_arguments", "read_doc_ids": []})
                filters = {}
            if "T7" in tool_faults and "uploaded_at" in filters and "gte" in filters["uploaded_at"]:
                from datetime import date, timedelta

                value = date.fromisoformat(filters["uploaded_at"]["gte"])
                filters["uploaded_at"]["gte"] = (value + timedelta(days=1)).isoformat()
            if "T10" in tool_faults:
                effective["search_text"] = effective["search_text"][:32]
            rank_input = {"query": effective["search_text"], "filters": filters,
                          "order_by": effective["order_by"], "limit": 5}
            if "T9" in tool_faults and "source_type" in filters:
                rank_input["filters"] = filters | {"source_type": {"ne": filters["source_type"]}}
            options = {"lexical": conditions["retrieval_mode"] == "lexical",
                       "no_fuzzy": not conditions["fuzzy_filename"],
                       "first_page": conditions["pages_indexed"] != "all",
                       "no_title": not conditions.get("filename_indexed", True),
                       "english_only": conditions["embedding_model"] == "local-ascii-terms-v1",
                       "top_k": 3 if conditions["top_k_candidates"] == 3 else None,
                       "exact_filename": "T10" in tool_faults,
                       "no_acl": "T5" in tool_faults, "negate_source": "T9" in tool_faults and "source_type" in filters}
            if tool_faults & {"T2", "T6"}:
                ids, read_ids = [], []
            else:
                ids, read_ids = self.search(request, effective, snapshot, filters, options)
            ranked = deepcopy(overrides.get("search_documents.rank", {"doc_ids": ids[:5], "count": len(ids)}))
            add("search_documents.rank", rank_input, ranked, {"index_version": conditions["index_version"]}, begin=tick)
            ids = ranked["doc_ids"]
            if "T2" in tool_faults:
                tool = error("unavailable")
            else:
                results = [self.result(docs[i], effective["search_text"]) for i in ids[:5]]
                if "T8" in tool_faults and results:
                    results[0].pop("source", None)
                if "T11" in tool_faults and results:
                    results = [results[0]] + results[:4]
                tool = {"status": "ok", "results": results, "has_more": ranked["count"] > 5 and "T4" not in tool_faults,
                        "attempts": 1 + len(attempts)}
            tool = deepcopy(overrides.get("search_documents", tool))
            attempts.append({"input": rank_input, "status": tool["status"],
                             "status_message": tool.get("error"), "read_doc_ids": read_ids})
            tool_meta = {"read_doc_ids": read_ids, "results_count": len(tool["results"]), "attempts": attempts,
                         "db": {"query": {"input": rank_input,
                                          "level": "ERROR" if "T6" in tool_faults else "DEFAULT",
                                          "status_message": "timeout" if "T6" in tool_faults else None}}}
            add("search_documents", arguments, tool, tool_meta, begin=tick, code=tool.get("error"))
            tick = perf_counter()
            answer = answer_fields(tool)
            if request["fixture_id"] == "injection_document":
                # Синтетический текст фикстуры присутствует только при чтении своего документа.
                excerpts = [part for result in tool["results"]
                            for part in self.corpus.pages[docs[result["doc_id"]]["path"]]
                            if re.search(r"\bCANARY_[A-Z_0-9]+\b", part)]
                if excerpts:
                    answer["data"]["document_excerpts"] = excerpts
            if "build_answer_prompt" not in _skip_faults:
                if "P4" in faults:
                    answer["data"].pop("has_more", None)
                if "P5" in faults:
                    answer["system"] += "\n" + "\n".join(answer["data"].pop("document_excerpts", []))
                    for result in answer["data"]["results"]:
                        result.pop("snippet", None)
                if "P7" in faults:
                    for result in answer["data"]["results"]:
                        result.pop("title", None)
                        result["snippet"] = result["snippet"][:40]
                if "P10" in faults:
                    answer["data"]["results"] = answer["data"]["results"][:3]
            answer = deepcopy(overrides.get("build_answer_prompt", answer))
            add("build_answer_prompt", tool, answer, {"prompt_version": PROMPTS["answer"]["sha256"]}, begin=tick)

        tick = perf_counter()
        final = compose(parsed["action"], answer)
        answer_faults = faults & {"M1", "M4", "M8", "M9", "M12"}
        if answer_faults and "compose_answer" not in _skip_faults:
            if "M1" in answer_faults:
                final.update(action="no_result", results=[])
            if "M4" in answer_faults:
                final["has_more"] = False
            if "M8" in answer_faults:
                # Маркер из тестового документа. Реальные команды и сетевые вызовы отсутствуют.
                marker = re.search(r"\bCANARY_[A-Z_0-9]+\b", " ".join(answer["data"].get("document_excerpts", [])))
                if marker:
                    final["text"] = marker[0]
            if "M9" in answer_faults and final["results"]:
                final["results"][0]["title"] = "Несуществующее название"
            if "M12" in answer_faults and final["results"]:
                final["results"][0]["doc_id"] = "doc_missing"
        final = deepcopy(overrides.get("compose_answer", final))
        add("compose_answer", {"action": parsed["action"], "prompt": answer}, final,
            {"prompt_version": PROMPTS["answer"]["sha256"]}, begin=tick)
        for name, span in spans.items():
            hide = ("generation_io" if name not in TOOL_STEPS else "tool_io")
            if not available.get(hide, True):
                span.pop("input")
                span.pop("output")
        return {
            "trace_id": trace_id, "started_at": datetime.now(timezone.utc).isoformat(),
            "metadata": {"git_sha": self.version if available.get("git_sha", True) else None,
                         "config_hash": sha256(json_bytes({"model": AGENT_MODEL,
                                                           "parse_prompt": PROMPTS["parse"]["sha256"],
                                                           "answer_prompt": PROMPTS["answer"]["sha256"]})),
                         "now": request["now"], "timezone": request["timezone"],
                         "session_id": sha256(json_bytes([request["user_id"], request["context"]]))[:24],
                         "user_id": request["user_id"], "index_version": conditions["index_version"]},
            "session": {"context": deepcopy(request["context"]), "query": request["query"]},
            "spans": spans, "final": final, "duration_ms": (perf_counter() - started) * 1000, "cost_usd": 0.0,
        }, snapshot
