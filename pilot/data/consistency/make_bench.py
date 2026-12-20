"""Слепые повторы Junkie full-02 на записанных входах. Запросов к модели нет."""

import argparse
import hashlib
import json
import random
import secrets
import sys
from collections import Counter
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

COMMIT = "73638022aa5c53a38137cfa95ca4efa3eaba7026"
CODE_HASH = "96e39bd82ade40073a88c01c5cece922ae51d1a10f6d0688a3f4bca279a1480d"
CORPUS_HASH = "61950179d27ea1abd8f68e1165c870a6c04b248e48f1cb049a2e74004c699020"
PREFIX = "junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb/eval/"
FILES = (
    "eval/ingestion/source_text.py", "junkie/archive.py", "junkie/openrouter.py",
    "junkie/prompts/choose.txt", "junkie/prompts/metadata.txt", "junkie/prompts/query.txt",
    "junkie/rules.py", "junkie/service.py",
)
STEPS = ("none", "query", "search_arguments", "search_documents", "answer")
FINAL = ("status", "action", "result_doc_ids", "has_more", "error_code")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(item):
    return (json.dumps(item, sort_keys=True, ensure_ascii=False, separators=(",", ":")) + "\n").encode()


def keep(record, fields):
    return {key: record[key] for key in fields if key in record}


def save(path: Path, data: bytes):
    tmp = path.with_suffix(".tmp")
    with tmp.open("xb") as stream:
        stream.write(data)
    tmp.replace(path)


def prepare(code: Path, corpus: Path, root: Path):
    files = {name: (code / name).read_bytes() for name in FILES}
    if sha(b"".join(files.values())) != CODE_HASH or sha(corpus.read_bytes()) != CORPUS_HASH:
        raise ValueError("Другая версия Junkie или корпуса")
    for name, data in files.items():
        path = root / "src" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        save(path, data)
    for package in ("junkie", "eval", "eval/ingestion"):
        (root / "src" / package / "__init__.py").touch()
    # Модули загружаются только после проверки исходников и создания временного пакета.
    sys.path.insert(0, str(root / "src"))
    try:
        from junkie import archive, service
    finally:
        sys.path.pop(0)

    with ZipFile(corpus) as z:
        docs = [json.loads(line) for line in z.read(PREFIX + "documents.jsonl").splitlines()]
        for doc in docs:
            path = root / doc["path"]
            data = z.read(PREFIX + doc["path"])
            if sha(data) != doc["sha256"]:
                raise ValueError("Повреждён документ")
            path.parent.mkdir(parents=True, exist_ok=True)
            save(path, data)
    index = archive.build_archive(root, docs)
    if any(index.documents[d["doc_id"]]["searchable"] != d["searchable"] for d in docs):
        raise ValueError("Не восстановлен индекс")
    return service.Service, archive._matches, index


class NeedResponse(Exception):
    """Для этого входа исходный ответ модели неприменим."""


class Recorded:
    def __init__(self, source, step):
        self.steps = source["row"]["trace"]["model_steps"]
        self.parameters = source["run"]["parameters"]
        self.calls = []
        self.step = step
        self.applied = False

    def complete_json(self, messages: list, *, purpose: str, max_tokens: int):
        if len(self.calls) >= len(self.steps):
            raise NeedResponse(purpose)
        saved = self.steps[len(self.calls)]
        if (purpose != saved["purpose"] or purpose not in {"query", "choose"}
                or sha(messages[0]["content"].encode()) != saved["prompt_sha256"]
                or json.loads(messages[-1]["content"]) != saved["input"]
                or max(1024, max_tokens) != self.parameters["max_tokens"]
                or not isinstance(saved.get("output"), dict)):
            raise NeedResponse(purpose)
        self.calls.append(purpose)
        plan = deepcopy(saved["output"])
        if self.step == "query" and purpose == "query" and plan.get("filters"):
            plan["filters"] = {}
            self.applied = True
        return plan


def without_time(row):
    row = deepcopy(row)
    for call in row["trace"]["calls"]:
        call.pop("duration_ms", None)
    return row


def replay(engine, source: dict, step: str):
    service, matches, index = engine
    session = source["session"]
    client = Recorded(source, step)
    archive = index.clone()
    agent = service(archive, "Junkie", client)
    call, search, finish = agent._call, archive.search, agent._finish

    def invoke(name: str, arguments: dict, user_id: str, **options):
        if step == "search_arguments" and name == "search_documents" and not client.applied:
            arguments = dict(arguments, query=session["query"])
            client.applied = True
        return call(name, arguments, user_id, **options)

    def retrieve(**args):
        if step == "search_documents" and not client.applied:
            args["ranking"] = "overlap"
            client.applied = True
        found = search(**args)
        agent.tool_calls[-1]["output"] = {
            "result_doc_ids": [card["doc_id"] for card in found["results"]],
            "has_more": found["has_more"],
            "after_filters": sum(matches(archive.documents[i], args["filters"]) for i in found["read_doc_ids"]),
        }
        return found

    def deliver(*args):
        result = finish(*args)
        if step == "answer" and result["status"] == "ok" and result["action"] == "search":
            result["result_doc_ids"] = result["result_doc_ids"][:1]
            client.applied = True
        return result

    agent._call, archive.search, agent._finish = invoke, retrieve, deliver
    result = agent.query(**keep(session, ("query", "user_id", "now", "timezone", "context")))
    row = keep(result, (*FINAL, "trace", "parsed_query"))
    row["id"] = session["id"]
    row["trace"]["metadata"] = {"git_sha": COMMIT}
    # Сохраняем только тот отпечаток, который клиент записал при исходном вызове.
    for index, item in enumerate(row["trace"].get("model_steps", [])):
        saved = client.steps[index]
        if "response_sha256" in saved:
            item["response_sha256"] = saved["response_sha256"]
    return without_time(row), client.applied


def cases(engine, source, excluded):
    session, run = source["session"], source["run"]
    if session["fixture_id"] != "base" or run["git_commit"] != COMMIT:
        raise ValueError("Нужна исходная запись full-02 base")
    baseline, _ = replay(engine, source, "none")
    if baseline != without_time(source["row"]):
        raise ValueError(f"Повтор отличается от оригинала {session['id']}")
    yield "none", baseline, False, False
    for step in STEPS[1:]:
        tag = {"source_id": session["id"], "step": step}
        try:
            row, applied = replay(engine, source, step)
        except NeedResponse as error:
            excluded.append(dict(tag, reason="needs_model", purpose=str(error)))
            continue
        if not applied:
            if row != baseline:
                raise ValueError("Отклонение до точки вмешательства")
            excluded.append(dict(tag, reason="not_applicable"))
            continue
        yield step, row, keep(row, FINAL) != keep(baseline, FINAL), row != baseline


def generate(engine, inputs: Path, out: Path, seed: str):
    rng = random.Random(seed)
    run_id = rng.randbytes(12).hex()
    sources, records, labels, excluded = {}, {}, [], []
    paths = sorted(inputs.glob("*.json"))
    if not paths:
        raise ValueError("Нет исходных записей")
    for path in paths:
        raw = path.read_bytes()
        source = json.loads(raw)
        original = source["session"]["id"]
        if original in sources:
            raise ValueError("Повтор идентификатора исходной записи")
        sources[original] = sha(raw)
        for step, row, changed, visible in cases(engine, source, excluded):
            uid = rng.randbytes(12).hex()
            data = {"run": dict(source["run"], run_id=run_id),
                    "session": dict(source["session"], id=uid), "row": dict(row, id=uid)}
            records[uid] = encode(data)
            labels.append(dict(id=uid, source_id=original, step=step, changed=changed,
                               visible=visible, sha256=sha(records[uid])))
    if len(records) != len(labels) or len(records) + len(excluded) != len(paths) * len(STEPS):
        raise ValueError("Нарушено соответствие ключа и записей")
    folder = out / "traces"
    folder.mkdir(parents=True)
    for uid in sorted(records):
        save(folder / f"{uid}.json", records[uid])
    labels.sort(key=lambda item: item["id"])
    for name, rows in (("labels", labels), ("excluded", excluded)):
        save(out / f"{name}.jsonl", b"".join(map(encode, rows)))
    report = {
        "seed": seed, "git_commit": COMMIT, "corpus_sha256": CORPUS_HASH, "code_sha256": CODE_HASH,
        "sources": sources, "steps": STEPS, "attempts": len(paths) * len(STEPS),
        "completed": len(records), "excluded": Counter(x["reason"] for x in excluded),
        "sha256": {p.name: sha(p.read_bytes()) for p in (Path(__file__), out / "labels.jsonl", out / "excluded.jsonl")},
        "traces_sha256": sha(b"".join(records[uid] for uid in sorted(records))),
    }
    save(out / "manifest.json", encode(report))
    print(len(records), "записей", len(excluded), "попыток учтено отдельно")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("code", "corpus", "inputs", "out"):
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--seed", default=secrets.token_hex(16))
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        engine = prepare(args.code, args.corpus, Path(tmp))
        generate(engine, args.inputs, args.out, args.seed)


if __name__ == "__main__":
    main()
