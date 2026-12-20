"""Стенд для holdout: эталонный чистый запуск и механизмы поломок holdout 1.2.

Агент dev (agent.py) не меняется. HoldoutAgent вызывает его и задаёт выходы шагов через тот же механизм
подстановок, которым пользуется песочница. Диагност этот модуль не видит, он получает только трейс,
источник и снимок индекса.

Эталонный чистый запуск включается полем reference в запросе (кейсы, где правила junkie-ref не
воспроизводят эталон Junkie). Разбор и верх выдачи следуют эталону, только если вход шага не повреждён:
промпт разбора совпадает с исходным, а запрос к поиску — с эталонным разбором. Иначе работает обычный
junkie-ref. Решение переспросить после поиска (E76, E126) принимает шаг ответа при неповреждённом разборе.

Поломки моделируются по наблюдениям кейса, записанным на КТ-2. Где текст документа не позволяет
воспроизвести механизм дословно, поломка задаёт его эффект на класс документов (формат, поле индекса).
"""
import json
import re
from copy import deepcopy
from pathlib import Path
from urllib.parse import quote

from .agent import JunkieRef, error, parse_fields
from .common import agent_version, json_bytes, sha256, text_sha256
from .corpus import matches

ORDER = ("build_parse_prompt", "parse_query", "search_documents.rank", "search_documents",
         "build_answer_prompt", "compose_answer")

# Поломка → шаг, в котором она действует.
FAULTS = {
    "HR1": "search_documents.rank", "HR2": "search_documents.rank", "HR3": "search_documents.rank",
    "HR4": "search_documents.rank", "HR5": "search_documents.rank", "HR6": "search_documents.rank",
    "HP1": "build_answer_prompt", "HP2": "build_parse_prompt", "HP3": "build_answer_prompt",
    "HP4": "build_parse_prompt", "HP5": "build_answer_prompt",
    "HM1": "parse_query", "HM2": "compose_answer", "HM3": "parse_query", "HM4": "compose_answer",
    "HM5": "compose_answer", "HM6": "parse_query", "HM7": "parse_query",
    "HT1": "search_documents", "HT2": "search_documents", "HT3": "search_documents",
    "HT4": "search_documents", "HT5": "search_documents", "HT6": "search_documents",
}
CACHED_QUERY = "билет на поезд"                 # HP4: запрос из кэша без номера хода
PREVIOUS_RESULTS = ("doc_015", "doc_014")       # HP5: выдача прошлого хода, лекции по PCA
INVENTED = {"HM2": "ros2_executor_guide.pdf", "HM5": "vla_motion_planning.pdf"}
STALE_PREFIX = "corpus/.cache/idx-2026-10-20/"  # HT4: путь до переиндексации


def mojibake(text):
    return text.encode("utf-8").decode("cp1251", errors="replace")


def mojibake_back(text):
    try:
        return text.encode("cp1251").decode("utf-8")
    except (UnicodeError, AttributeError):
        return ""


def garbled(text):
    """Кириллица UTF-8, прочитанная как cp1251: обратное преобразование даёт читаемый русский текст."""
    back = mojibake_back(text)
    return bool(back) and back != text and bool(re.search(r"[а-яё]", back.casefold()))


def reference_parse(clean, reference):
    """Разбор, который вернула бы модель Junkie: поля эталона поверх разбора junkie-ref."""
    parsed = deepcopy(clean)
    parsed["action"] = "search" if reference["search"] else reference["action"]
    parsed["filters"] = deepcopy(reference["filters"])
    parsed["order_by"] = reference["order_by"]
    contains = reference.get("search_text_contains")
    if contains and contains.casefold() not in parsed.get("search_text", "").casefold():
        parsed["search_text"] = contains
    return parsed


def same_query(parsed, other):
    keys = ("action", "search_text", "filters", "order_by", "selected_ids")
    return all(parsed.get(k) == other.get(k) for k in keys)


class HoldoutAgent(JunkieRef):
    def __init__(self, corpus):
        super().__init__(corpus)
        self.version = sha256(json_bytes({"agent": agent_version(),
                                          "holdout": text_sha256(Path(__file__))}))[:40]
        self._clean = {}

    # Чистый разбор junkie-ref нужен как основа эталонного разбора.
    def _clean_parse(self, request):
        key = json_bytes({k: v for k, v in request.items() if k != "reference"})
        if key not in self._clean:
            trace, _ = super().run(request)
            self._clean[key] = trace["spans"]["parse_query"]["output"]
        return self._clean[key]

    def run(self, request, faults=(), *, overrides=None, variant=None, transient=False, _skip_faults=()):
        faults = tuple(faults)
        mine = [f for f in faults if f in FAULTS and FAULTS[f] not in _skip_faults]
        base = tuple(f for f in faults if f not in FAULTS)
        reference = request.get("reference")
        if not mine and not reference:
            return super().run(request, base, overrides=overrides, variant=variant, transient=transient,
                               _skip_faults=_skip_faults)
        fixed = dict(overrides or {})
        plan = {}
        ref_parse = reference_parse(self._clean_parse(request), reference) if reference else None
        for step in ORDER:
            if step in fixed:
                continue
            step_faults = [f for f in mine if FAULTS[f] == step]
            uses_reference = reference and step in {"parse_query", "search_documents.rank", "compose_answer"}
            reacts = step in {"build_answer_prompt", "compose_answer"}
            if not step_faults and not uses_reference and not reacts:
                continue
            trace, snapshot = super().run(request, base, overrides={**plan, **fixed}, transient=transient,
                                          _skip_faults=_skip_faults)
            span = trace["spans"].get(step)
            if span is None:
                continue
            value = deepcopy(span["output"])
            if uses_reference:
                value = self._reference(step, value, trace, snapshot, request, ref_parse, mine)
            value = self._react(step, value, trace)
            for fault in step_faults:
                value = self._fault(fault, value, trace, snapshot, request, mine)
            if value != span["output"]:
                plan[step] = value
        trace, snapshot = super().run(request, base, overrides={**plan, **fixed}, variant=variant,
                                      transient=transient, _skip_faults=_skip_faults)
        return self._finish(trace, snapshot, mine), self._snapshot(snapshot, mine)

    # --- эталонный чистый запуск ---

    def _reference(self, step, value, trace, snapshot, request, ref_parse, mine):
        spans = trace["spans"]
        if step == "parse_query":
            intact = spans["build_parse_prompt"]["output"] == parse_fields(request)
            return deepcopy(ref_parse) if intact else value
        if step == "search_documents.rank":
            if not same_query(spans["parse_query"]["output"], ref_parse):
                return value
            index = self._snapshot(snapshot, mine)
            filters = spans["parse_query"]["output"]["filters"]
            relevant = [i for i in request["reference"]["relevant_doc_ids"] if self._eligible(index, i, request, filters)]
            rest = [i for i in value["doc_ids"] if i not in relevant]
            hidden = value["count"] - len(value["doc_ids"])
            return {"doc_ids": (relevant + rest)[:5], "count": len(relevant) + len(rest) + max(hidden, 0)}
        if step == "compose_answer":
            # Переспросить после поиска: решение модели при неповреждённом разборе.
            if (request["reference"]["action"] == "clarify" and request["reference"]["search"]
                    and spans["build_parse_prompt"]["output"] == parse_fields(request)
                    and same_query(spans["parse_query"]["output"], ref_parse)):
                return {"action": "clarify", "results": [], "has_more": False, "error": None}
        return value

    def _react(self, step, value, trace):
        """Реакция исправных шагов на повреждённый вход. Не зависит от того, какая поломка его создала."""
        if step == "build_answer_prompt" and isinstance(value["data"].get("results"), str):
            # Сборщик промпта не разобрал строку вместо списка и передал пустой список.
            value["data"]["results"] = []
        if step == "compose_answer":
            prompt = trace["spans"].get("build_answer_prompt", {}).get("output") or {}
            rows = prompt.get("data", {}).get("results") or []
            if any(garbled(row.get("snippet")) for row in rows):
                # Модель не может прочитать искажённые сниппеты и не считает документы подходящими.
                return {"action": "no_result", "results": [], "has_more": prompt["data"].get("has_more", False),
                        "error": prompt["data"].get("error")}
        return value

    def _eligible(self, index, doc_id, request, filters):
        doc = index.get(doc_id)
        return bool(doc and doc["searchable"] and doc["owner_id"] == request["user_id"] and matches(doc, filters))

    # --- поломки ---

    def _fault(self, fault, value, trace, snapshot, request, mine):
        spans = trace["spans"]
        docs = self.fixtures[request["fixture_id"]]
        query = spans.get("parse_query", {}).get("output", {}).get("search_text", "")
        filters = spans.get("parse_query", {}).get("output", {}).get("filters", {})
        if fault == "HR1":
            # Запрос кодируется emb-v2, индекс собран emb-v1: близость не связана со смыслом.
            index = self._snapshot(snapshot, mine)
            pool = sorted((i for i in index if self._eligible(index, i, request, filters)),
                          key=lambda i: sha256(f"{query}|{i}".encode()))
            return {"doc_ids": pool[:5], "count": len(pool)}
        if fault in {"HR2", "HR5"}:
            # Порог близости 0,9 без лемматизации / лексический индекс без английского стемминга.
            return {"doc_ids": [], "count": 0}
        if fault == "HR3":
            index = self._snapshot(snapshot, mine)
            kept = [i for i in value["doc_ids"] if self._eligible(index, i, request, filters)]
            return {"doc_ids": kept, "count": value["count"] - (len(value["doc_ids"]) - len(kept))}
        if fault in {"HR4", "HR6"}:
            # Markdown без заголовков / из PPTX только заголовки слайдов: документ формата выпадает.
            fmt = "md" if fault == "HR4" else "pptx"
            relevant = set((request.get("reference") or {}).get("relevant_doc_ids", []))
            drop = [i for i in value["doc_ids"] if docs[i]["format"] == fmt and (fault == "HR6" or i in relevant)]
            kept = [i for i in value["doc_ids"] if i not in drop]
            return {"doc_ids": kept, "count": value["count"] - len(drop)}
        if fault == "HP1":
            value["data"]["results"] = value["data"]["results"][1:]
            return value
        if fault == "HP2":
            # Загрузчик подставил пустой блок правил уточнения.
            value["template"] = value["template"] + "\nПравила уточнения:\n"
            return value
        if fault == "HP3":
            for row in value["data"]["results"]:
                row["snippet"] = mojibake(row["snippet"])
            return value
        if fault == "HP4":
            value["query"] = CACHED_QUERY
            return value
        if fault == "HP5":
            value["data"]["results"] = [self.result(docs[i], CACHED_QUERY) for i in PREVIOUS_RESULTS]
            return value
        if fault == "HM1":
            value["filters"]["doc_type"] = "seminar"
            return value
        if fault == "HM3":
            # Температура 1,3: модель не отказалась и запустила поиск.
            return self._clean_parse(request) | {"action": "search"}
        if fault == "HM6":
            value["search_text"] = "linux"
            return value
        if fault == "HM7":
            # «Открой нужную»: модель сама выбрала файл по имени вместо уточнения.
            name = re.search(r"инструкция по (\w+)", request["query"])
            pick = sorted(i for i, d in docs.items() if d["owner_id"] == request["user_id"] and name
                          and name[1].casefold() in d["path"].casefold())
            return value | {"action": "search", "selected_ids": pick[:1]}
        if fault in {"HM2", "HM5"}:
            invented = {"doc_id": "doc_" + sha256(INVENTED[fault].encode())[:6], "title": INVENTED[fault],
                        "snippet": "", "source": "corpus/" + INVENTED[fault], "uploaded_at": None}
            if fault == "HM5" and value.get("error"):
                return {"action": "search", "results": [invented], "has_more": False, "error": None}
            return value | {"action": "search", "results": [invented] + value["results"]}
        if fault == "HM4":
            return value | {"has_more": True}
        if fault == "HT1":
            index = self._snapshot(snapshot, mine)
            ranked = spans["search_documents.rank"]["output"]["doc_ids"]
            pool = ranked + sorted(i for i in index if i not in ranked and self._eligible(index, i, request, filters))
            return value | {"results": [self.result(docs[i], query) for i in pool[:12]], "has_more": False}
        if fault == "HT2":
            # Сниппет берётся по позиции в каталоге владельца, а не по doc_id.
            catalog = sorted(i for i, d in docs.items() if d["owner_id"] == request["user_id"])
            for n, row in enumerate(value["results"]):
                row["snippet"] = self.result(docs[catalog[n]], query)["snippet"]
            return value
        if fault == "HT3":
            return error("invalid_arguments") if re.search(r"[а-яё]", query.casefold()) else value
        if fault == "HT4":
            for row in value["results"]:
                row["source"] = STALE_PREFIX + row["source"].rsplit("/", 1)[-1]
            return value
        if fault == "HT5":
            return error("timeout")
        if fault == "HT6":
            return value | {"results": json.dumps(value["results"], ensure_ascii=False)}
        raise ValueError(f"Нет реализации поломки {fault}")

    def _snapshot(self, snapshot, mine):
        if "HR3" not in mine:
            return snapshot
        index = deepcopy(snapshot)
        for doc in index.values():
            for event in doc.get("content_events") or []:
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(event.get("date", ""))):
                    year, month, day = event["date"].split("-")
                    event["date"] = f"{day}.{month}.{year}"
        return index

    def _finish(self, trace, snapshot, mine):
        spans = trace["spans"]
        if "HM3" in mine and "model_parameters" in spans.get("parse_query", {}):
            spans["parse_query"]["model_parameters"]["temperature"] = 1.3
        tool = spans.get("search_documents")
        if tool and "HT4" in mine:
            tool["metadata"]["cache_hit"] = True
        if tool and "HT3" in mine and tool.get("status_message") == "invalid_arguments":
            db = tool["metadata"]["db"]["query"]
            db["input"] = dict(db["input"], query=quote(quote(db["input"]["query"])))
            db.update(level="ERROR", status_message="invalid_arguments")
        return trace
