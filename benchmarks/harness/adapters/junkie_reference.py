"""Эталоны значений из контракта и наблюдаемых входов."""
import json
import re
from datetime import date, timedelta
from difflib import SequenceMatcher

from pydantic import BaseModel, Field

from ..adapter import ReferenceContract
from ..common import PROMPTS, bounded_history, filename, prompt
from ..corpus import matches, words
from ..query import FILE, FORMATS
from .junkie_documents import title_and_text, valid_doc_ids
from .junkie_schema import SCHEMA


def requested_name(query):
    text = query.casefold()
    quoted = re.compile(r'["«“]([^"«»“”\n/]+\.(?:' + FORMATS + r'))["»”]')
    names = set(quoted.findall(text))
    names.update(FILE.findall(quoted.sub(" ", text)))
    return names.pop() if len(names) == 1 else None


def one_typo(left, right):
    """Одна вставка, замена, удаление или перестановка соседних букв."""
    if len(left) > len(right):
        left, right = right, left
    if left == right or len(right) - len(left) > 1:
        return False
    i = next((i for i, char in enumerate(left) if char != right[i]), len(left))
    if len(left) != len(right):
        return left[i:] == right[i + 1:]
    return left[i + 1:] == right[i + 1:] or left[i:i + 2][::-1] + left[i + 2:] == right[i:]


def file_candidates(query, eligible):
    """None означает обычный запрос, пустой список означает отсутствие имени в каталоге."""
    name = requested_name(query)
    if not name:
        return None
    stem, extension = name.rsplit(".", 1)
    numbered = re.match(r"^\d{3}_", name)
    exact, close, variants = [], [], []
    for key, row in eligible.items():
        title = filename(row["path"]).casefold()
        base = title if numbered else re.sub(r"^\d{3}_", "", title)
        if name in {title, base}:
            exact.append(key)
        elif base.endswith("." + extension):
            other = base.rsplit(".", 1)[0]
            if other.startswith((stem + "_", stem + " ", stem + "-")):
                variants.append(key)
            # Одной похожести строк мало. Длинные имена могут отличаться целым словом.
            if (one_typo(stem, other) and re.findall(r"\d+", stem) == re.findall(r"\d+", other)
                    and SequenceMatcher(None, name, base).ratio() >= 0.87):
                close.append(key)
    if exact or close:
        return exact or close
    return variants if len(variants) > 1 else []


def named_document(query, complaint, eligible, *, strict=False):
    if strict:
        candidates = file_candidates(query, eligible)
        if candidates is not None:
            return candidates[0] if len(candidates) == 1 else None

    def terms(text):
        if strict:
            # Расширение и части одного слова в CamelCase не дают два независимых совпадения.
            return set(words(text.casefold(), False)).difference(FORMATS.split("|"))
        return set(words(text, False))

    titles = {doc_id: terms(filename(row["path"])) for doc_id, row in eligible.items()}
    for text, other in ((query, complaint), (complaint, query)):
        exact = [doc_id for doc_id, row in eligible.items()
                 if filename(row["path"]).casefold() in text.casefold()]
        if len(exact) == 1:
            return exact[0]
        tokens = terms(text)
        near = [doc_id for doc_id, title in titles.items() if len(tokens & title) >= 2]
        if len(near) == 1:
            return near[0]
        # Одно слово из названия может совпасть случайно. Проверяем, что
        # общие слова запроса и жалобы указывают только на один файл.
        if query:
            tokens &= terms(other)
            if sum(bool(title & tokens) for title in titles.values()) != 1:
                continue
        long_terms = {term for term in tokens if re.fullmatch(r"[a-z][a-z0-9]{5,}", term)}
        distinctive = [doc_id for doc_id, title in titles.items() if title & long_terms]
        if not near and len(distinctive) == 1:
            return distinctive[0]
    return None


def stated_filters(query, now=None):
    filters = {}
    formats = set(re.findall(r"(?<![\w.])(?:pdf|docx|pptx|markdown|md)(?![\w.])", query.casefold()))
    if len(formats) == 1:
        fmt = formats.pop()
        filters["format"] = "md" if fmt == "markdown" else fmt
    if re.search(r"сохран[её]нн\w*\s+ссыл", query.casefold()) and "без" not in query.casefold():
        filters["source_type"] = "url"
    text = query.casefold()
    if re.search(r"\bбез\s+(?:сохран[её]нных\s+)?ссылок\b", text):
        filters["source_type"] = "file"
    if now and "за последнюю неделю" in text:
        try:
            today = date.fromisoformat(now[:10])
            filters["uploaded_at"] = {"gte": (today - timedelta(days=6)).isoformat(),
                                      "lt": (today + timedelta(days=1)).isoformat()}
        except ValueError:
            pass
    months = "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split()
    after = re.search(r"\bпосле\s+(\d{1,2})\s+([а-я]+)\s+(\d{4})\b", text)
    if after and after[2] in months and re.search(r"добав|загруж", text):
        try:
            cutoff = date(int(after[3]), months.index(after[2]) + 1, int(after[1]))
            filters["uploaded_at"] = {"gte": (cutoff + timedelta(days=1)).isoformat()}
        except ValueError:
            pass
    return filters


def trim_expansion(text, tokens):
    # После переноса фильтров в отдельные поля часть слов запроса исчезает.
    # Оставшиеся слова должны идти в том же порядке, без добавок посередине.
    parts = text.split()
    vocabulary = set(tokens)
    kept = [w for w in parts if set(re.findall(r"\w+", w.casefold())) <= vocabulary]
    original = " ".join(kept)
    if len(kept) == len(parts) or original not in " ".join(parts) or not words(original, False):
        return text
    order = iter(tokens)
    return original if all(w in order for w in re.findall(r"\w+", original.casefold())) else text


def literal_search(fields, parsed, source=None):
    """Вариант разбора для повтора по словам пользователя."""
    text = parsed.get("search_text")
    if (parsed.get("action") != "search" or fields.get("context") or parsed.get("selected_ids")
            or not isinstance(text, str) or len(text) > TEXT_CHARS or len(fields["query"]) > QUERY_CHARS):
        return parsed
    query = fields["query"].casefold()
    tokens = re.findall(r"\w+", query)
    filters = dict(parsed["filters"])
    fmt = parsed["filters"].get("format")
    if isinstance(fmt, str) and fmt.casefold() not in tokens and "format" not in stated_filters(query):
        del filters["format"]
    if parsed["filters"].get("source_type") in ("file", "url") and not re.search(r"\b(ссылк|файл|url|link|file)", query):
        del filters["source_type"]
    if source and any(doc.get("query_hits") for doc in source.values()):
        hints = {"seminar": r"\b(семинар|seminar)", "application_form": r"\b(бланк|заявлен|форм|form|application)"}
        hint = hints.get(filters.get("doc_type"))
        if hint and not re.search(hint, query):
            del filters["doc_type"]
    return parsed | {"filters": filters, "search_text": trim_expansion(text, tokens)}


def explicit_order(query):
    if re.search(r"\bсначала\s+новые\b", query.casefold()):
        return "uploaded_at_desc"
    return None


def eligible_documents(trace, source, filters):
    return {doc_id: row for doc_id, row in source.items()
            if row["owner_id"] == trace["metadata"]["user_id"]
            and row["searchable"] and matches(row, filters)}


def shown_result(row, existing):
    return {"doc_id": row["doc_id"], "title": filename(row["path"]), "source": row["path"],
            "snippet": existing.get("snippet", ""), "uploaded_at": row["uploaded_at"]}


def needs_list(trace):
    session = trace["session"]
    query = session["query"].casefold().replace("ё", "е")
    return (not session["context"] and not FILE.search(query)
            and bool(re.search(r"\b(?:перв|втор|трет|четверт|пят)\w*\s+из (них|этого списка|этих)\b", query)))


def selected_document(trace, source, *, strict=False):
    """Одна явная позиция из последнего списка документов в диалоге."""
    query = trace["session"]["query"].casefold()
    positions = {"первый": 0, "первую": 0, "второй": 1, "вторую": 1, "третий": 2, "третью": 2,
                 "четвертый": 3, "четвертую": 3, "пятый": 4, "пятую": 4}
    query = query.replace("ё", "е")
    positions |= {str(i): i - 1 for i in range(1, 6)}
    choices = re.findall(r"\b(?:" + "|".join(positions) + r")\b", query)
    if len(choices) != 1:
        return None
    choice = choices[0]
    noun = r"(?:документ|файл|бланк|ссылку)"
    if strict:
        noun += r"|из этих|из этого списка"
    if not re.search(rf"(?:\b{choice}\s+(?:{noun}|из них|из списка)\b|"
                     rf"(?:\b{noun}\s*№?|\bпокажи|\bоткрой|№)\s*{choice}\s*[.?!]*$|^{choice}[.?!]*$)", query):
        return None
    position = positions[choice]
    for turn in reversed(trace["session"]["context"]):
        if "result_doc_ids" not in turn:
            continue
        ids = turn["result_doc_ids"]
        if not isinstance(ids, list) or len(ids) <= position or not isinstance(ids[position], str):
            return None
        doc = source.get(ids[position])
        if doc and doc["owner_id"] == trace["metadata"]["user_id"] and doc["searchable"]:
            return ids[position]
        break
    return None


def required_results(trace, source, complaint, *, strict=False):
    query = trace["session"]["query"]
    tool = trace["spans"].get("search_documents", {}).get("input", {})
    filters = tool.get("filters", {})
    parse = trace["spans"].get("parse_query", {})
    if parse.get("input") and parse.get("output") and filters == parse["output"].get("filters"):
        filters = literal_search(parse["input"], parse["output"], source)["filters"]
    eligible = eligible_documents(trace, source, filters | stated_filters(query, trace["metadata"].get("now")))
    named = named_document(query, complaint, eligible, strict=strict)
    if named:
        return {named}
    match = re.search(r"\b(перв\w*|втор\w*)\s+(?:из них|бланк)", query.casefold())
    if match:
        pos = int(match[1].startswith("втор"))
        prior = next((turn["result_doc_ids"] for turn in reversed(trace["session"]["context"])
                      if "result_doc_ids" in turn), [])
        if len(prior) > pos:
            return {prior[pos]}
    return set()


def final_is_valid(trace, source, required, expected_action=None, *, exact=False):
    spans = trace["spans"]
    final = trace["final"]
    results = final["results"]
    if not valid_doc_ids(results):
        return False
    doc_ids = [row["doc_id"] for row in results]
    if exact and (doc_ids != list(required) or final["has_more"] is not False):
        return False
    parsed = spans.get("parse_query", {}).get("output", {})
    if final.get("error") or final.get("text") or not required.issubset(doc_ids):
        return False
    if expected_action and final["action"] != expected_action and not (
            expected_action == "search" and final["action"] == "no_result" and not required):
        return False
    if parsed.get("action") != "search":
        return not results and final["action"] == parsed.get("action") and final["has_more"] is False
    tool = spans.get("search_documents", {}).get("output", {})
    rank = spans.get("search_documents.rank", {}).get("output", {})
    filters = parsed["filters"] | stated_filters(trace["session"]["query"], trace["metadata"].get("now"))
    eligible = eligible_documents(trace, source, filters)
    if (tool.get("status") != "ok" or results != tool.get("results")
            or len(doc_ids) != len(set(doc_ids)) or len(doc_ids) > 5
            or final["action"] != ("search" if results else "no_result")
            or final["has_more"] != tool.get("has_more")
            or final["has_more"] != (rank.get("count", 0) > 5)):
        return False
    if not results and not parsed.get("search_text") and filters and eligible:
        return False
    return all(doc_id in eligible and row.get("source") == eligible[doc_id]["path"]
               and row.get("title") == filename(eligible[doc_id]["path"])
               for doc_id, row in zip(doc_ids, results))


def replacement(step, trace, source, required, reference=None):
    reference = reference or {}
    if reference.get("kind") == "source_match":
        # Совпадение слов можно проверить в выдаче. Подставлять сам найденный ID нельзя.
        required = required.difference(reference["doc_ids"])
        reference = {}
    spans = trace["spans"]
    span = spans.get(step, {})
    original = span.get("output")
    tool = spans.get("search_documents", {})
    ranked = spans.get("search_documents.rank", {}).get("output", {})
    if original is None:
        return None
    if step == "build_parse_prompt":
        return span["input"] | {"context": bounded_history(trace["session"]["context"]),
                                "template": PROMPTS["parse"]["text"], "schema": SCHEMA}
    if step == "parse_query":
        schema = span["input"]["schema"]
        query = span["input"]["query"]
        requested = {k: v for k, v in stated_filters(query, span["input"].get("now")).items() if k in schema}
        requested |= {k: v for k, v in reference.get("filters", {}).items() if k in schema}
        value = literal_search(span["input"], original, source)
        value = value | {"filters": value["filters"] | requested,
                         "order_by": explicit_order(query) or original["order_by"]}
        if reference.get("from_history"):
            return value | {"action": "search", "selected_ids": reference["doc_ids"], "search_text": ""}
        if reference.get("missing_list"):
            return value | {"action": "clarify", "selected_ids": [], "search_text": ""}
        expected = parse_action(reference.get("action"))
        if expected and expected != original.get("action"):
            value["action"] = expected
            if expected == "search" and not value.get("search_text"):
                value["search_text"] = query
        return value
    if step in {"search_documents", "search_documents.rank"}:
        arguments = tool.get("input", {})
        eligible = eligible_documents(trace, source, arguments.get("filters", {}))
        rows = tool.get("output", {}).get("results", [])
        existing = {row["doc_id"]: row for row in rows} if valid_doc_ids(rows) else {}
        candidates = [doc_id for doc_id in ranked.get("doc_ids", []) if isinstance(doc_id, str) and doc_id in eligible]
        required_eligible = sorted(required & eligible.keys())
        if reference.get("from_history"):
            candidates = required_eligible
            count = len(candidates)
        elif not arguments.get("query") and not arguments.get("selected_ids"):
            order = arguments.get("order_by")
            if order not in {"relevance", "uploaded_at_desc", "uploaded_at_asc", "newest", "oldest"}:
                return None
            candidates = list(eligible)
            if order != "relevance":
                candidates.sort(key=lambda doc_id: eligible[doc_id]["uploaded_at"],
                                reverse=order in {"newest", "uploaded_at_desc"})
            count = len(candidates)
        elif ranked.get("count", 0) <= 5:
            candidates = list(dict.fromkeys(required_eligible + candidates))
            count = len(candidates)
        else:
            candidates = list(dict.fromkeys(required_eligible + candidates))
            count = ranked["count"]
        if candidates:
            if step == "search_documents.rank":
                return {"doc_ids": candidates[:5], "count": count}
            return {"status": "ok", "results": [shown_result(eligible[key], existing.get(key, {}))
                                                for key in candidates[:5]],
                    "has_more": count > 5, "attempts": 1}
    if step == "build_answer_prompt":
        return {"system": PROMPTS["answer"]["text"], "data": tool["output"]}
    if step == "compose_answer":
        data = (span["input"].get("prompt") or {}).get("data", {})
        if data:
            return {"action": "search" if data["results"] else "no_result",
                    "results": data["results"], "has_more": data.get("has_more", False), "error": data.get("error")}
    return None


def parse_action(final_action):
    """Действие итога → действие разбора: no_result получается из поиска без результатов."""
    return "search" if final_action == "no_result" else final_action


def owner_catalog(trace, source):
    """Каталог документов пользователя для модели: без содержимого и путей каталогов."""
    user = trace["metadata"]["user_id"]
    return [[doc_id, filename(row["path"]), row["format"], row["source_type"], row["uploaded_at"]]
            for doc_id, row in sorted(source.items()) if row["owner_id"] == user and row["searchable"]]


def rules_reference(trace, source, complaint, *, strict=False):
    """Эталон итога, который правила строят без модели: файл из жалобы или явные ограничения запроса."""
    query = trace["session"]["query"]
    now = trace["metadata"].get("now")
    if strict:
        catalog = eligible_documents(trace, source, {})
        candidates = file_candidates(query, catalog)
        if candidates is not None:
            if len(candidates) > 1:
                return None
            return {"basis": "rules", "kind": "named_document", "from_filename": True, "complete": True,
                    "action": "search" if candidates else "no_result", "doc_ids": candidates,
                    "filters": stated_filters(query, now), "order_by": explicit_order(query)}
        if needs_list(trace):
            return {"basis": "rules", "kind": "named_document", "missing_list": True, "complete": True,
                    "action": "clarify", "doc_ids": [], "filters": {}, "order_by": None}
    required = required_results(trace, source, complaint, strict=strict)
    constraints = stated_filters(query, now)
    order = explicit_order(query)
    if required:
        return {"basis": "rules", "kind": "named_document", "action": None,
                "doc_ids": sorted(required), "filters": constraints, "order_by": order}
    candidate = title_and_text(trace, eligible_documents(trace, source, constraints))
    if candidate:
        return {"basis": "rules", "kind": "source_match", "action": None,
                "doc_ids": [candidate], "filters": constraints, "order_by": order}
    if constraints or order:
        return {"basis": "rules", "kind": "explicit_constraints", "action": None,
                "doc_ids": [], "filters": constraints, "order_by": order}
    return None


def verify_reference(trace, source, proposal):
    """Проверка предложенного эталона по источнику. Возвращает принятую часть и отклонённые элементы."""
    if not proposal:
        return None, []
    user = trace["metadata"]["user_id"]
    owned = {doc_id: row for doc_id, row in source.items() if row["owner_id"] == user and row["searchable"]}
    rejected, filters = [], {}
    for key, value in (proposal.get("filters") or {}).items():
        if key in SCHEMA and any(matches(row, {key: value}) for row in owned.values()):
            filters[key] = value
        else:
            rejected.append(f"filters.{key}")
    scope = {doc_id: row for doc_id, row in owned.items() if matches(row, filters)}
    doc_ids = []
    for doc_id in proposal.get("doc_ids") or []:
        if doc_id in scope:
            doc_ids.append(doc_id)
        else:
            rejected.append(f"doc_ids.{doc_id}")
    action = proposal.get("action")
    if action in {"refuse", "clarify", "no_result"} and doc_ids:
        rejected.append("action")
        action = None
    if action == "search" and not doc_ids and not filters:
        action = None
    if not (doc_ids or filters or action):
        return None, rejected
    return {"basis": "model", "kind": "model_reference", "action": action, "doc_ids": doc_ids[:5],
            "filters": filters, "order_by": None}, rejected


ACTIONS = {"search", "no_result", "refuse", "clarify"}


def parse_reference(content, known_doc_ids):
    """Строгая схема ответа: лишние поля, чужие ID и неизвестные фильтры отклоняются."""
    proposal = json.loads(content)
    if not isinstance(proposal, dict) or not set(proposal) <= {"action", "doc_ids", "filters"}:
        raise ValueError("unexpected reference fields")
    action = proposal.get("action")
    if action is not None and action not in ACTIONS:
        raise ValueError("unknown action")
    doc_ids = proposal.get("doc_ids") or []
    if (not isinstance(doc_ids, list) or len(doc_ids) > 5
            or any(not isinstance(d, str) or d not in known_doc_ids for d in doc_ids)):
        raise ValueError("unknown document")
    filters = proposal.get("filters") or {}
    if not isinstance(filters, dict) or any(key not in SCHEMA for key in filters):
        raise ValueError("unknown filter")
    for key, value in filters.items():
        if key in {"content_date", "uploaded_at"}:
            allowed = {"gte", "lt", "event"} if key == "content_date" else {"gte", "lt"}
            if (not isinstance(value, dict) or not value or not set(value) <= allowed
                    or any(not isinstance(v, str) for v in value.values())):
                raise ValueError("invalid range")
        elif not isinstance(value, str):
            raise ValueError("invalid filter value")
    return {"action": action, "doc_ids": list(dict.fromkeys(doc_ids)), "filters": filters}


# Пределы текста в запросе эталона. В dev и holdout запрос до 88 символов, реплика до 193:
# на обычных трейсах запрос к модели не меняется, на огромных эталон всё равно запрашивается.
QUERY_CHARS, TEXT_CHARS = 1000, 500


def clip(text, limit):
    return text[:limit] if isinstance(text, str) and len(text) > limit else text


def reference_payload(context, complaint, config):
    turns = [dict(turn, content=clip(turn["content"], TEXT_CHARS)) if "content" in turn else turn
             for turn in context.get("context", [])[-4:]]
    parse = dict(context["parse"])
    if "search_text" in parse:
        parse["search_text"] = clip(parse["search_text"], TEXT_CHARS)
    payload = {"query": clip(context["query"], QUERY_CHARS), "context": turns, "parse": parse,
               "final": context["final"]}
    if payload["query"] is not context["query"]:
        payload["query_truncated"] = True
    if config.get("include_complaint", False):
        payload["complaint"] = complaint[:1000]
    if context.get("verify_source"):
        # Независимый эталон не должен копировать уже принятые решения агента.
        del payload["parse"], payload["final"]
        payload["archive_policy"] = {
            "refuse": "Просьба о действии или актуальных сведениях за пределами личного архива.",
            "clarify": "Без уточнения непонятно, какой именно файл открыть.",
            "no_result": "Ищут файл в архиве и нет подходящего по названию или содержанию.",
            "search": "Есть подходящий файл. Допустимы опечатки в имени. Укажи только необходимые ID.",
        }
    if config.get("include_source_catalog", False):
        payload["catalog"] = {"columns": ["doc_id", "filename", "format", "source_type", "uploaded_at"],
                              "rows": context.get("catalog") or []}
        if context.get("verify_source"):
            payload["catalog"]["rows"] = rank_catalog(payload["catalog"]["rows"], context, complaint)
        if context.get("matches"):
            payload["matched_documents"] = context["matches"]
    return payload


class DateRange(BaseModel, extra="forbid"):
    gte: str | None
    lt: str | None


class EventRange(DateRange):
    event: str | None


class Filters(BaseModel, extra="forbid"):
    format: str | None
    source_type: str | None
    doc_type: str | None
    filename: str | None
    uploaded_at: DateRange | None
    content_date: EventRange | None


class Reference(BaseModel, extra="forbid"):
    action: str | None
    doc_ids: list[str] = Field(max_length=5)
    filters: Filters


def rank_catalog(rows, context, complaint):
    query = set(words(context["query"]))
    shown = set() if context.get("verify_source") else set(context["final"]["doc_ids"])
    seen = set() if context.get("verify_source") else set(context.get("read_doc_ids", []))
    titles = {row[0]: {"path": row[1]} for row in rows}
    named = named_document("", complaint, titles)

    def priority(row):
        doc_id, title = row[:2]
        if doc_id == named or title.casefold() in complaint.casefold() or doc_id in complaint:
            return 0, 0
        if doc_id in shown:
            return 1, 0
        if doc_id in context.get("matches", {}):
            return 2, -len(context["matches"][doc_id])
        return 2 if doc_id in seen else 3, -len(query.intersection(words(title)))

    return sorted(rows, key=priority)


REFERENCE = ReferenceContract(PROMPTS["reference"]["text"], reference_payload, parse_reference,
                              Reference, rank_catalog)


ARCHIVE_PROMPTS = PROMPTS | {"reference": prompt("archive_reference")}


CURRENT_ENGINE = "local-contract-checks-v8"
SELECTION_ENGINES = {"local-contract-checks-v7", CURRENT_ENGINE}
SELECTION_PROMPTS = PROMPTS | {"reference": prompt("archive_selection")}


def run_prompts(verify_source, engine=None):
    if verify_source and engine in SELECTION_ENGINES:
        return SELECTION_PROMPTS
    return ARCHIVE_PROMPTS if verify_source else PROMPTS
