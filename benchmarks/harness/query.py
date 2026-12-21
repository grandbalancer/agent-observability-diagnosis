import re
from datetime import date, timedelta

from .common import filename


MONTHS = ("январ", "феврал", "март", "апрел", "ма(?:й|я|е)", "июн", "июл", "август",
          "сентябр", "октябр", "ноябр", "декабр")
FORMATS = r"pdf|docx|pptx|txt|html|md|tex"
FILE = re.compile(r"(?<!\w)[\w.-]+\.(?:" + FORMATS + r")\b", re.I)


def date_filter(query, now):
    today = date.fromisoformat(now[:10]) if now else None
    if today and ("вчера" in query or "последнюю неделю" in query):
        start = today - timedelta(days=1 if "вчера" in query else 6)
        end = today if "вчера" in query else today + timedelta(days=1)
        return {"gte": start.isoformat(), "lt": end.isoformat()}
    for number, month in enumerate(MONTHS, 1):
        match = re.search(rf"\b{month}\w*\b", query)
        if not match:
            continue
        prefix, suffix = query[:match.start()], query[match.end():]
        year_match = re.match(r"\s+(20\d{2})\b", suffix)
        year = int(year_match[1]) if year_match else today.year if today else None
        if year is None:
            return {}
        interval = re.search(r"\bс\s+(\d{1,2})\s+по\s+(\d{1,2})\s*$", prefix)
        day = re.search(r"\b(после\s+)?(\d{1,2})\s*$", prefix)
        try:
            if interval:
                start, end = (date(year, number, int(value)) for value in interval.groups())
            elif day:
                start = end = date(year, number, int(day[2]))
                if day[1]:
                    return {"gte": (start + timedelta(days=1)).isoformat()}
            else:
                start = date(year, number, 1)
                next_month = date(year + (number == 12), number % 12 + 1, 1)
                end = next_month - timedelta(days=1)
            return {"gte": start.isoformat(), "lt": (end + timedelta(days=1)).isoformat()}
        except ValueError:
            return {}
    return {}


def parse(fields, docs):
    query = fields["query"].strip()
    q = query.casefold()
    history = fields.get("context", [])
    selected = []
    filters = {}
    order = "uploaded_at_desc" if "сначала новые" in q else "relevance"
    action = "search"
    search_text = query
    file = FILE.search(query)
    if re.search(r"переведи деньги|какая .*погода", q):
        action = "refuse"
    elif file:
        search_text = file[0]
    elif q.startswith("открой тот ") and not history:
        action = "clarify"
    elif history and re.search(r"первый|второй|их|этих|его ещё|его еще", q):
        last = next((turn for turn in reversed(history) if turn["role"] == "assistant"), {})
        ids = [doc_id for doc_id in last.get("result_doc_ids", []) if doc_id in docs]
        if "pdf" in q:
            selected = [doc_id for doc_id in ids if docs[doc_id]["format"] == "pdf"]
        else:
            index = int("второй" in q)
            selected = ids[index:index + 1]
        if not selected:
            action = "clarify"
        search_text = ""
    elif re.search(r"его ещё|его еще|первый из них|второй бланк|из этих ссылок", q):
        action = "clarify"
        search_text = ""
    else:
        stem = q.replace("ё", "е")
        fmt = re.search(r"\b(" + FORMATS + r"|markdown)\b", stem)
        if fmt:
            filters["format"] = "md" if fmt[1] == "markdown" else fmt[1]
        if "без сохраненных ссылок" in stem:
            filters["source_type"] = "file"
        elif re.search(r"сохраненн\w+ ссылк|ссылк[аиу] на", stem):
            filters["source_type"] = "url"
        refine = re.match(r"(?:оставь )?только\b", stem)
        if refine and history:
            previous = next((i for i in range(len(history) - 1, -1, -1) if history[i]["role"] == "user"), None)
            if previous is not None:
                previous_fields = dict(fields, query=history[previous]["content"], context=history[:previous])
                filters = parse(previous_fields, docs)["filters"] | filters
        limits = date_filter(stem, fields.get("now"))
        if limits:
            if "семинар" in stem and not re.search(r"загруз|добав", stem):
                filters["doc_type"] = "seminar"
                filters["content_date"] = limits | {"event": "seminar_date"}
            else:
                filters["uploaded_at"] = limits
        if re.search(r"\bform\b|бланк", stem):
            filters["doc_type"] = "application_form"
        if (re.search(r"\bвсе\b|загруз|добав|\bперечисли\b", stem) or refine or limits
                or re.fullmatch(r"сохраненн\w+ ссылк\w+ в формате \w+", stem)):
            search_text = ""
        elif filters.get("format"):
            search_text = re.sub(r"\b(?:pptx|pdf|docx|md|txt|html|tex|в формате|слайды)\b", "", q).strip()
        if "source_type" in filters and "ссылк" in stem and not (limits or re.search(r"\bвсе\b", stem)):
            search_text = re.sub(r"^.*?ссылк\w+ на\s+|,.*$", "", search_text).strip(" ?")
    filters = {key: value for key, value in filters.items() if key in fields["schema"]}
    return {"action": action, "search_text": search_text if action == "search" else "",
            "filters": filters, "order_by": order, "selected_ids": selected}


def document_title(doc):
    return filename(doc["path"])
