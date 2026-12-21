"""Проверка плана поиска по запросу и восстановленному индексу Junkie."""

import re
from datetime import date, timedelta

from benchmarks.harness.adapters.junkie_reference import stated_filters
from .checks import LIST_WORDS


def upload_range(text, now, year_policy):
    from junkie.rules import _dates

    if not re.search(r"\b(?:загруз|загруж|добав|сохран|upload|added)", text):
        return None
    if re.search(r"\b(?:семинар|экзамен|лекци|событи)", text):
        return None
    if re.search(r"\b(?:не раньше|не позже|не позднее|не ранее|не старше|между|с начала|начиная|заканчивая)\b", text):
        return None
    found = list(_dates(text, date.fromisoformat(now[:10]).year))
    if len(found) != 1:
        return None
    day, (start, end) = found[0]
    implicit = not re.search(r"\d{4}", text[start:end])
    if implicit and year_policy != "current":
        return None

    prefix = text[:start].rstrip()
    span = re.search(r"\b(?:с|от)\s+(\d{1,2})\s+(по|до)$", prefix)
    tomorrow = day + timedelta(days=1)
    if span:
        if not 1 <= int(span[1]) <= day.day:
            return None
        last = tomorrow if span[2] == "по" or "включительно" in text[end:] else day
        first = day.replace(day=int(span[1]))
        if first >= last:
            return None
        bounds = {"gte": first.isoformat(), "lt": last.isoformat()}
    elif re.search(r"\bпо$", prefix):
        bounds = {"lt": tomorrow.isoformat()}
    elif re.search(r"\bпосле$", prefix):
        bounds = {"gte": tomorrow.isoformat()}
    elif re.search(r"\b(?:до|раньше)$", prefix):
        bounds = {"lt": (tomorrow if "включительно" in text[end:] else day).isoformat()}
    elif re.search(r"\bс$", prefix):
        bounds = {"gte": day.isoformat()}
    else:
        bounds = {"gte": day.isoformat(), "lt": tomorrow.isoformat()}
    return bounds, implicit


def list_only(text, filters):
    # Сбрасывать строку можно, только если запрос целиком описан свойствами файлов.
    if not filters or set(filters) - {"format", "source_type", "uploaded_at"}:
        return False
    words = set(re.findall(r"\w+", text))
    if "source_type" not in filters and words.intersection({"ссылки", "ссылок", "без"}):
        return False
    words -= LIST_WORDS | {"я", "что", "какие", filters.get("format")}
    if filters.get("format") == "md":
        words.discard("markdown")
    if "uploaded_at" in filters:
        from junkie.rules import MONTHS

        words -= {"с", "по", "до", "после", "раньше", "за", "года", "включительно"}
        words = {w for w in words if not w.isdigit() and not w.startswith((*MONTHS, "загруз", "загруж", "добав"))}
    return not words


def constraint_probe(trace, engine, before, year_policy="current"):
    plan = trace["spans"].get("parse_query", {}).get("output", {})
    if plan.get("action") != "search" or not before or not before["attempts"]:
        return None
    filters = plan.get("filters", {})
    text = trace["session"]["query"].casefold()
    count = before["attempts"][0]["after_filters"]
    docs = [d for d in engine.archive.documents.values()
            if d["owner_id"] == trace["metadata"]["user_id"] and d["searchable"]]

    def replace(kind, field, value, reason, **details):
        changed = filters.copy()
        if value is None:
            del changed[field]
        else:
            changed[field] = value
        total = sum(engine.matches(doc, changed) for doc in docs)
        evidence = dict(field=field, actual=filters.get(field), expected=value,
                        before_count=count, after_count=total, **details)
        return dict(kind=kind, change={"filters": changed}, reason=reason,
                    next="Сравнить выдачу после изменения одного фильтра.", evidence=evidence)

    if count == 0 and not before["result_doc_ids"]:
        from junkie.archive import SUPPORTED
        from junkie.rules import TYPE_WORDS

        for field, value in filters.items():
            if isinstance(value, str) and not value.strip():
                return replace("empty_filter", field, None, f"Пустой фильтр {field} исключил все файлы.")
        for field, supported in (("doc_type", TYPE_WORDS), ("format", SUPPORTED)):
            if field in filters and filters[field] not in supported and not any(
                    d.get(field) == filters[field] for d in docs):
                reason = f"Индексатор не создаёт {field} со значением {filters[field]}. Фильтр исключил все файлы."
                probe = replace("unsupported_filter", field, None, reason, supported=sorted(supported))
                probe["next"] = "Сверить допустимые значения в схеме запроса и в индексаторе."
                return probe
        if "filename" in filters and "doc_type" in filters and filters["filename"].casefold() in text:
            probe = replace("extra_filter", "doc_type", None, "Фильтр по типу исключил файл с указанным именем.")
            if probe["evidence"]["after_count"]:
                return probe

    if trace["session"]["context"] or "filename" in filters or "content_date" in filters:
        return None
    explicit = stated_filters(text)
    if re.search(r"\bкак файл(?:ы)?\b|\bas files?\b", text):
        explicit["source_type"] = "file"
    interval = upload_range(text, trace["metadata"]["now"], year_policy)
    if interval:
        bounds, implicit = interval
        if bounds != filters.get("uploaded_at"):
            if implicit:
                return replace("year", "uploaded_at", bounds, "Год не указан. По настройке берём год обращения.",
                               year_policy=year_policy)
            return replace("explicit", "uploaded_at", bounds, "Границы даты загрузки расходятся с запросом.")
        explicit["uploaded_at"] = bounds
    for field, value in explicit.items():
        if filters.get(field) != value and not re.search(r"\b(?:не|кроме|вместо|except|not)\b", text):
            return replace("explicit", field, value, f"Условие {field} в запросе расходится с планом поиска.")
    if plan.get("query") and filters == explicit and count and list_only(text, filters):
        return dict(kind="duplicate", change={"query": ""},
                    reason="Пользователь перечислил только свойства файлов. В строке поиска остался текст.",
                    next="Повторить поиск с теми же фильтрами и пустой строкой.",
                    evidence=dict(field="query", actual=plan["query"], expected="", before_count=count, after_count=count))
    return None
