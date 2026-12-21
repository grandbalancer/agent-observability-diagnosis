"""Собрать трейсы Junkie на открытых запросах пилота через локальный CLIProxyAPI."""

import argparse
import json
from pathlib import Path

from benchmarks.harness.common import json_bytes, jsonl, sha256, write_json
from benchmarks.harness.model import append_row

from .checks import DOCUMENTS
from .engine import Engine
from .prepare import COMMIT
from .traces import pick, read
from .suggest import client as sol_client

REQUESTS_SHA = "63fbf89a18abb984d036d80b9b1cb08bc0ff67c9d7a2cd4d61a5d92d0bcd6618"
CONTROL_SHA = "319fe6ba5a76ffdef7557fb249df76af457393e5460699a4a390fe84da305e6d"
CHALLENGE_SHA = "47c8890d7d532f36a9ecc567e6128ae5299086409fe9306f58875179b6ca8fb0"
RESERVE_SHA = "e13061f527e09c8b940f197f9b9d166379b5a2ca67e1dc073acd09e35ff83474"
TRANSFER_SHA = "977603a400900c1b60060b0466a8e5d8da7944cd1cb2460f5565cdea6c94fb79"


def public_choice(data):
    names = {d["doc_id"]: Path(d["path"]).name for d in DOCUMENTS}
    ids = [item["doc_id"] for item in data["candidates"]]
    return dict(data, candidates=[{"doc_id": i, "filename": names[i]} for i in ids])


def verify_choices(folder):
    calls = [r for r in jsonl(folder / "usage.jsonl") if r["purpose"] == "choose"]
    for call in calls:
        case = call["analysis_id"].rsplit("/", 1)[-1]
        data = json.loads((folder / "traces" / f"{case}.json").read_text(encoding="utf-8"))
        run = data["run"]
        prompt = next(p["text"] for p in run["prompts"] if p["name"] == "choose")
        step = next(s for s in data["row"]["trace"]["model_steps"] if s["purpose"] == "choose")
        messages = [{"role": "system", "content": prompt},
                    {"role": "user", "content": json.dumps(public_choice(step["input"]), ensure_ascii=False)}]
        request = dict(run["parameters"], messages=messages, response_format={"type": "json_object"})
        if sha256(json_bytes(request)) != call["request_sha256"]:
            raise ValueError(f"Не совпал фактический запрос выбора {case}")


class Sol:
    def __init__(self, model, trace_id, journal):
        self.model = model.for_analysis(trace_id)
        self.journal = journal
        self.calls = []

    def complete_json(self, messages, *, purpose, max_tokens):
        if purpose not in ("query", "choose"):
            raise ValueError("Поддерживаются только разбор и выбор файла")
        if purpose == "choose":
            # Названия из текста документов остаются локально.
            data = public_choice(json.loads(messages[-1]["content"]))
            messages = [messages[0], {"role": "user", "content": json.dumps(data, ensure_ascii=False)}]
        request = dict(self.model.parameters, messages=messages,
                       response_format={"type": "json_object"}, max_tokens=max(1024, max_tokens))
        estimate = len(self.model.encoding.encode_ordinary(json_bytes(request).decode()))
        content, usage = self.model._ask(request, estimate, timeout=60)
        value = json.loads(content)
        if not isinstance(value, dict):
            raise ValueError("От модели ожидался объект JSON")
        record = dict(analysis_id=self.model.analysis_id, purpose=purpose,
                      response_sha256=sha256(json_bytes(value)), **usage)
        if purpose == "choose":
            record["candidate_fields"] = ["doc_id", "filename"]
        self.calls.append(record)
        append_row(self.journal, record)
        return value


def collect(engine, client, session):
    archive = engine.archive.clone()
    search = archive.search
    agent = engine.service(archive, "Junkie", client)

    def record_search(**args):
        found = search(**args)
        agent.tool_calls[-1]["output"] = {
            "result_doc_ids": [d["doc_id"] for d in found["results"]],
            "has_more": found["has_more"],
            "after_filters": sum(engine.matches(archive.documents[i], args["filters"])
                                 for i in found["read_doc_ids"]),
        }
        return found

    archive.search = record_search
    result = agent.query(**pick(session, ("query", "user_id", "now", "timezone", "context")))
    row = pick(result, ("status", "action", "result_doc_ids", "has_more", "error_code",
                        "trace", "parsed_query"))
    row["id"] = session["id"]
    row["trace"]["metadata"] = {"git_sha": COMMIT}
    if isinstance(client, Sol):
        steps = row["trace"].get("model_steps", [])
        for step, call in zip(steps, client.calls, strict=True):
            step["response_sha256"] = call["response_sha256"]
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("code", "corpus", "requests", "out"):
        parser.add_argument("--" + option, type=Path, required=True)
    args = parser.parse_args()
    sessions = jsonl(args.requests)
    digest = sha256(json_bytes(sessions))
    if digest not in {REQUESTS_SHA, CONTROL_SHA, CHALLENGE_SHA, RESERVE_SHA, TRANSFER_SHA}:
        parser.error("Сетевой запуск разрешён только для зафиксированных учебных запросов")

    run_id = "new-" + digest[:12]
    model = sol_client()
    engine = Engine(args.code, args.corpus)
    prompts = Path(engine.folder.name) / "src/junkie/prompts"
    run = {"run_id": run_id, "git_commit": COMMIT, "parameters": model.parameters,
           "prompts": [{"name": name, "text": (prompts / f"{name}.txt").read_text()}
                       for name in ("query", "choose")]}
    for session in sessions:
        case = session["id"]
        path = args.out / "traces" / f"{case}.json"
        if not path.exists():
            client = Sol(model, f"{run_id}/{case}", args.out / "usage.jsonl")
            row = collect(engine, client, session)
            write_json(path, {"run": run, "session": session, "row": row})
        trace = read(path)
        if trace["trace_id"] != f"{run_id}/{case}" or trace["session"]["query"] != session["query"]:
            raise ValueError(f"Запись {case} относится к другому запросу")
        result = engine.run(trace)
        print(trace["trace_id"], result["action"], flush=True)


if __name__ == "__main__":
    main()
