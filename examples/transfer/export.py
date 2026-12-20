"""Подготовка входов ALFWorld и WebShop из открытого набора AgentErrorBench."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

from examples.retail.dataset import REVISION

BASE = f"https://raw.githubusercontent.com/THU-KEG/TrajDebug/{REVISION}/"
SOURCES = Path(__file__).with_name("sources.txt")


def key(path):
    return sha256(path.encode()).hexdigest()


def inputs(folder, domain):
    pairs = (line.split() for line in SOURCES.read_text().splitlines())
    for checksum, name in pairs:
        if name.startswith(f"data/agentdebugbench/{domain}/"):
            yield name, checksum, folder / domain / "source" / f"{key(name)}.json"


def read_file(entry):
    name, checksum, path = entry
    if path.exists():
        raw = path.read_bytes()
    else:
        with urlopen(BASE + name, timeout=40) as response:
            raw = response.read()
    if sha256(raw).hexdigest() != checksum:
        raise ValueError(f"Изменился файл {name}")
    if not path.exists():
        path.write_bytes(raw)
    return json.loads(raw)


def trace(entry):
    messages = read_file(entry)["messages"]
    steps = [{"name": m["role"], "input": None, "output": m["content"]} for m in messages]
    query = next(m["content"] for m in messages if m["role"] == "user")
    final = next(m["content"] for m in reversed(messages) if m["role"] == "assistant")
    return {"trace_id": key(entry[0]), "query": query, "steps": steps, "final": final}


def select(folder, domain):
    (folder / domain / "source").mkdir(parents=True, exist_ok=True)
    # Одна и та же задача встречается в запусках нескольких моделей.
    with ThreadPoolExecutor(4) as pool:
        rows = sorted(pool.map(trace, inputs(folder, domain)), key=lambda row: row["trace_id"])
    tasks = {}
    for row in rows:
        query = row["query"]
        marker = "Your task is:"
        task = query.partition(marker)[2].partition("\n")[0].strip()
        if query.count(marker) != 1 or not task:
            raise ValueError(f"Не удалось выделить задание {row['trace_id']}")
        tasks.setdefault(task, row)
    if len(tasks) != {"alfworld": 59, "webshop": 20}[domain]:
        raise ValueError(f"Изменился состав заданий {domain}")
    return list(tasks.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    for domain in ("alfworld", "webshop"):
        rows = select(args.folder, domain)
        out = args.folder / domain / "selected.jsonl"
        out.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
        print(domain, len(rows))


if __name__ == "__main__":
    main()
