"""Проверить выбор файла с историей диалога и совпадениями слов из запроса."""

import argparse
import json
from pathlib import Path

from benchmarks.harness.common import json_bytes, jsonl, sha256
from benchmarks.harness.model import append_row

from .collect import public_choice
from .engine import Engine, RecordedClient
from .suggest import client
from .traces import load, pick, read

DATA = Path(__file__).parent / "data"
MODES = ("names", "history", "matches")


def examples(archives):
    traces = load(archives)
    for name in ("control", "new", "challenge", "reserve", "transfer"):
        traces.extend(read(p) for p in sorted((DATA / name / "traces").glob("*.json")))
    return [t for t in traces if "choose" in t["spans"] and t["session"]["context"]]


def request(trace, engine, mode):
    data = public_choice(trace["spans"]["choose"]["input"])
    if mode != "names":
        data["context"] = trace["session"]["context"]
    terms = set(engine.tokenize(data["query"] + " " + data["search_terms"]))
    for item in data["candidates"]:
        if "резюме" in item["filename"].lower():
            item["filename"] = "резюме" + Path(item["filename"]).suffix
        if mode == "matches":
            doc = engine.archive.documents[item["doc_id"]]
            item["matched_terms"] = sorted(terms.intersection(doc["terms"]))
    prompt = (Path(engine.folder.name) / "src/junkie/prompts/choose.txt").read_text()
    messages = [{"role": "system", "content": prompt},
                {"role": "user", "content": json.dumps(data, ensure_ascii=False)}]
    return dict(model="gpt-6.2-sol", max_tokens=1024, stream=False, reasoning_effort="medium",
                messages=messages, response_format={"type": "json_object"})


class Choice(RecordedClient):
    """Воспроизводим план и проверяем прежний список кандидатов до нового выбора."""

    def __init__(self, trace, decision):
        super().__init__(trace["model_steps"], None)
        self.decision = decision

    def complete_json(self, messages, *, max_tokens, purpose):
        original = super().complete_json(messages, max_tokens=max_tokens, purpose=purpose)
        return self.decision if purpose == "choose" else original


def run(archives, code, corpus, live=None):
    engine = Engine(code, corpus)
    traces = examples(archives)
    if sha256(json_bytes([t["session"] for t in traces])) != "14340210a8506cd04400df87de11333573e486e5cfe0bad1d885a409baaf53a0":
        raise ValueError("Состав диалогов изменился")
    for trace in traces:
        engine.run(trace)
    path = live or DATA / "history.jsonl"
    records = {r["id"]: r for r in jsonl(path)} if path.exists() else {}
    model = client() if live else None
    for repeat in range(3):
        for trace in traces:
            for mode in MODES[repeat:] + MODES[:repeat]:
                key = f'{trace["trace_id"]}/{mode}/{repeat + 1}'
                body = request(trace, engine, mode)
                if live and key not in records:
                    call = model.for_analysis(key)
                    tokens = len(call.encoding.encode_ordinary(json_bytes(body).decode()))
                    text, usage = call._ask(body, tokens, timeout=60)
                    records[key] = dict(id=key, decision=json.loads(text), usage=usage)
                    append_row(path, records[key])
                row = records[key]
                if row["usage"]["request_sha256"] != sha256(json_bytes(body)):
                    raise ValueError("Изменился вход выбора " + key)
                agent = engine.service(engine.archive.clone(), "Junkie", Choice(trace, row["decision"]))
                result = agent.query(**trace["session"], **pick(trace["metadata"], ("now", "timezone", "user_id")))
                if result["status"] != "ok" or agent.client.calls != ["query", "choose"]:
                    raise ValueError("Не воспроизведён выбор " + key)
                print(json.dumps(dict(id=key, **pick(result, ("action", "result_doc_ids")))), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("archives", "code", "corpus"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--live", type=Path, help="Отправить учебные запросы в CLIProxyAPI и записать ответы")
    run(**vars(parser.parse_args()))
