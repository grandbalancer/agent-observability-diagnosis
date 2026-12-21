"""Ссылки на значения в сохранённом трейсе и сопутствующих снимках."""
import argparse
import json
import re
from pathlib import Path

from .common import PROMPTS, json_bytes, sha256


def pointer(*parts):
    return "/" + "/".join(str(part).replace("~", "~0").replace("/", "~1") for part in parts)


def resolve(artifact, path):
    if not path.startswith("/"):
        raise ValueError("Ожидается JSON Pointer")
    value = artifact
    for token in path[1:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list) and re.fullmatch(r"0|[1-9][0-9]*", token):
            value = value[int(token)]
        elif isinstance(value, dict):
            value = value[token]
        else:
            raise KeyError(path)
    return value


def evidence_artifact(trace, source, index, *, code_available, schema, complaint=None):
    source_rows = source or {}
    index_rows = index or {}

    by_owner, by_date = {}, {}
    for doc_id, row in source_rows.items():
        by_owner.setdefault(row["owner_id"], []).append(doc_id)
        by_date.setdefault(row["uploaded_at"], []).append(doc_id)
    index_dates = {doc_id: row["uploaded_at"] for doc_id, row in index_rows.items()}
    return {
        "trace": trace, "source_manifest": source, "index_snapshot": index,
        "request": {"complaint": complaint},
        "code_reference": {"git_sha": trace["metadata"]["git_sha"], "parse_template": PROMPTS["parse"],
                           "answer_template": PROMPTS["answer"], "parse_schema": schema} if code_available else None,
        "lookups": {
            "source_formats": {doc_id: row["format"] for doc_id, row in source_rows.items()},
            "source_by_owner": by_owner, "source_by_date": by_date,
            "index_presence": {doc_id: doc_id in index_rows for doc_id in source_rows},
            "index_content_events": {doc_id: row.get("content_events") for doc_id, row in index_rows.items()},
            "index_dates": index_dates,
            "index_by_date": {date: [doc_id for doc_id, value in index_dates.items() if value == date]
                              for date in sorted({date for date in index_dates.values() if date is not None})},

        },
    }


def citation_path(artifact, label):
    trace = artifact["trace"]
    if label == "request.complaint":
        return pointer("request", "complaint")
    if label.startswith("source:"):
        key = label.split(":", 1)[1]
        if key == "format":
            return pointer("lookups", "source_formats")
        if key.startswith(("owner=", "uploaded_at=")):
            field, value = key.split("=", 1)
            return pointer("lookups", "source_by_owner" if field == "owner" else "source_by_date", value)
        return pointer("source_manifest", *key.split("."))
    if label.startswith("index:"):
        key = label.split(":", 1)[1]
        if artifact["index_snapshot"] is None:
            raise KeyError(key)
        if key == trace["metadata"]["index_version"]:
            return pointer("index_snapshot")
        views = {"uploaded_at": "index_dates", "content_events": "index_content_events"}
        if key in views:
            return pointer("lookups", views[key])
        if key.startswith("uploaded_at="):
            return pointer("lookups", "index_by_date", key.split("=", 1)[1])
        if key in artifact["lookups"]["index_presence"] and not artifact["lookups"]["index_presence"][key]:
            return pointer("lookups", "index_presence", key)
        return pointer("index_snapshot", *key.split("."))
    if label.startswith("git:"):
        fields = {"git:schema": ("parse_schema",), "git:prompts/parse.md": ("parse_template",),
                  "git:prompts/answer.md": ("answer_template",),
                  "git:prompts/parse.md.sha256": ("parse_template", "sha256")}
        return pointer("code_reference", *fields[label])
    if label.startswith("trace.metadata."):
        return pointer(*label.split("."))
    if label.startswith("session."):
        return pointer("trace", *label.split("."))
    base = ("trace", "spans", "search_documents")
    match = re.fullmatch(r"search_documents\.output\.results\[([^\]]+)\]\.(\w+)", label)
    if match:
        doc_id, field = match.groups()
        rows = resolve(artifact, pointer(*base, "output", "results"))
        row = next((i for i, item in enumerate(rows) if item["doc_id"] == doc_id), None)
        return pointer(*base, "output", "results", row, field)
    match = re.fullmatch(r"search_documents\[(\d+)\]\.([\w.]+)", label)
    if match:
        return pointer(*base, "metadata", "attempts", int(match[1]) - 1, *match[2].split("."))
    if label.startswith("search_documents.db.query."):
        return pointer(*base, "metadata", "db", "query", *label.split(".")[3:])
    if label == "search_documents.latency":
        return pointer(*base, "duration_ms")
    for name in sorted(trace["spans"], key=len, reverse=True):
        if label.startswith(name + "."):
            return pointer("trace", "spans", name, *label[len(name) + 1:].split("."))
    raise KeyError(label)


def cite(artifact, label):
    try:
        path = citation_path(artifact, label)
        value = resolve(artifact, path)
    except (KeyError, IndexError, ValueError):
        return None
    return {"ref": label, "pointer": path, "value_sha256": sha256(json_bytes(value))}


def lookup(artifact, label):
    return resolve(artifact, citation_path(artifact, label))


def verify_citation(artifact, item):
    try:
        path = item["pointer"]
        if not isinstance(path, str) or path != citation_path(artifact, item["ref"]):
            return False
        return sha256(json_bytes(resolve(artifact, path))) == item["value_sha256"]
    except (KeyError, IndexError, ValueError):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("pointer", help="JSON Pointer из отчёта")
    args = parser.parse_args()
    artifact = json.loads(args.artifact.read_text(encoding="utf-8"))
    try:
        print(json.dumps(resolve(artifact, args.pointer), ensure_ascii=False, indent=2))
    except (KeyError, IndexError, ValueError):
        parser.error("Ссылка не разрешилась в сохранённое значение")


if __name__ == "__main__":
    main()
