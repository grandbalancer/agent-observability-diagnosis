"""Экспорт поисковых трейсов Junkie из full-02.zip для общего диагноста."""

import argparse
import json
import re
from collections.abc import Iterator
from pathlib import Path
from zipfile import ZipFile

from benchmarks.junkie.traces import load, pick

MAX_TEXT = 512
MAX_IDS = 5
ORDER = ("query", "search_documents", "choose", "get_document")
PRIVATE = re.compile(r"\S*@\S*|\d(?:[ ()-]?\d){9,}")


def redact(value: object) -> object:
    if isinstance(value, str):
        value = PRIVATE.sub("[скрыто]", value)
        if len(value) > MAX_TEXT:
            return value[:MAX_TEXT] + f" [обрезано символов: {len(value) - MAX_TEXT}]"
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value


def model(step: dict) -> dict:
    args = dict(step["input"])
    if "candidates" in args:
        args["candidates"] = [{"doc_id": c["doc_id"]} for c in args["candidates"]]
    if "context" in args:
        args["context"] = [turn if turn["role"] == "user" else pick(turn, ("role", "result_doc_ids"))
                           for turn in args["context"]]
    return dict(name=step["purpose"], input=args, output=step["output"])


def tool(call: dict) -> dict:
    args = dict(call["arguments"])
    if "filename_fallback" in call:
        args["filename_fallback"] = call["filename_fallback"]
    result = pick(call, ("status", "error_code", "status_message", "output"))
    ids = call["read_doc_ids"]
    result["read_doc_ids"] = ids[:MAX_IDS]
    if len(ids) > MAX_IDS:
        result["read_doc_ids_omitted"] = len(ids) - MAX_IDS
    return dict(name=call["name"], input=args, output=result, error=call["status"] == "error")


def steps(trace: dict) -> list[dict]:
    # В full-02 шаги модели и инструментов записаны раздельно.
    # Порядок вызовов задаёт Service.query в junkie/service.py.
    calls = [model(step) for step in trace["model_steps"]]
    calls.extend(tool(call) for call in trace["calls"])
    calls.sort(key=lambda call: ORDER.index(call["name"]))
    result = trace["final"]
    calls.append(dict(name="response", input=None, output=result, error=result["status"] == "error"))
    return calls


def export(archives: Path) -> Iterator[dict]:
    traces = load(archives, "02")
    with ZipFile(archives / "full-02.zip") as archive:
        run = json.loads(archive.read("junkie/run.json"))

    if run["config"].get("dirty_worktree") is not False:
        raise ValueError("Не удалось подтвердить версию кода запуска")
    for trace in traces:
        yield dict(trace_id=trace["trace_id"], metadata=pick(trace["metadata"], ("run_git_commit",)),
                   query=redact(trace["session"]["query"]), steps=redact(steps(trace)), final=redact(trace["final"]))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, default=Path(".venv/junkie"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = list(export(args.archives))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="\n") as file:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False), file=file)


if __name__ == "__main__":
    main()
