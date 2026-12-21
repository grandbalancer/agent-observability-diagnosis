"""Путь документов от запроса до ответа по тем данным, которые есть в трейсе."""
import re
from html import escape

from ..common import filename
from ..evidence import cite, lookup


def document_files(titles, read, has_index):
    files = []
    owner = read("trace.metadata.user_id") if titles else None
    for doc, title in titles.items():
        source = read(f"source:{doc}")
        index = read(f"index:{doc}")
        own = None
        if source and owner and source.get("owner_id"):
            own = source["owner_id"] == owner
        name, date = "", None
        if own:
            name = filename(read(f"source:{doc}.path") or "")
            date = read(f"source:{doc}.uploaded_at")
        if own is False:
            read(f"source:{doc}.owner_id")
        files.append({"id": doc, "own": own, "name": name, "date": date,
                      "title": title if own is not False else "",
                      "indexed": bool(index) if has_index else None})
    return files


def ordered_ids(rows, titles, ranked):
    order = []
    for row in rows:
        doc = row.get("doc_id") if isinstance(row, dict) else row
        if not isinstance(doc, str) or not re.fullmatch(r"[\w-]+", doc):
            order.append("?")
            continue
        order.append(doc)
        if not ranked:
            name = row.get("title") if isinstance(row, dict) else ""
            titles[doc] = name if isinstance(name, str) else ""
    return order


def with_document_path(report, artifact):
    citations = {item["ref"]: item for item in report["citations"]}
    path = []
    titles = {}

    def read(field):
        link = cite(artifact, field)
        if link:
            citations.setdefault(field, link)
            return lookup(artifact, field)
        return None

    def stage(title, field, more=None, *, ranked=False):
        rows = read(field)
        if not isinstance(rows, list):
            return
        order = ordered_ids(rows, titles, ranked)
        path.append({"title": title, "field": field, "ids": order, "more": read(more) if more else None})

    read("parse_query.input.query")
    read("parse_query.output.action")
    if (artifact["trace"].get("session") or {}).get("context"):
        read("session.context")
        read("build_parse_prompt.output.context")
    tool = read("search_documents.input")
    if isinstance(tool, dict):
        if tool.get("selected_ids"):
            stage("Выбор из истории", "search_documents.input.selected_ids")
        read("search_documents.db.query.input")
        read("search_documents.metadata.read_doc_ids")
        read("search_documents.rank.output.count")
        stage("Ранжирование", "search_documents.rank.output.doc_ids", ranked=True)
        stage("Ответ поиска", "search_documents.output.results", "search_documents.output.has_more")
    data = "build_answer_prompt.output.data"
    stage("Данные в промпте", data + ".results", data + ".has_more")
    stage("Ответ агента", "compose_answer.output.results", "compose_answer.output.has_more")
    read("compose_answer.output.action")
    for doc in (report.get("reference") or {}).get("doc_ids") or []:
        titles.setdefault(doc, "")
    files = document_files(titles, read, artifact["index_snapshot"] is not None)
    return report | {"document_path": path, "document_files": files,
                     "evidence": list(citations), "citations": list(citations.values())}


def document_table(report):
    def flag(value):
        return "Да" if value is True else "Нет" if value is False else ""

    lines = ["", "## Как менялась выдача", "",
              "| Этап | Документы по порядку | Есть ещё | Поле трейса |", "|---|---|---|---|"]
    for item in report["document_path"]:
        ids = ", ".join(f"`{doc}`" for doc in item["ids"]) or "Пустой список"
        more = flag(item["more"])
        lines.append(f"| {item['title']} | {ids} | {more} | `{item['field']}` |")
    if report.get("document_files"):
        def cell(value):
            return escape(" ".join(value.split())).replace("|", "&#124;").replace("`", "&#96;")

        lines += ["", "| Документ | Имя в выдаче | Файл в архиве | Загружен | Владелец совпал | В индексе |",
                  "|---|---|---|---|---|---|"]
        for row in report["document_files"]:
            lines.append(f"| `{row['id']}` | {cell(row['title'])} | {cell(row['name'])} | {row['date'] or ''} | "
                         f"{flag(row['own'])} | {flag(row['indexed'])} |")
    return lines
