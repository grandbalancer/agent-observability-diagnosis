"""Подготовка входов из закреплённых выгрузок TrajDebug."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from diagnose.common import write_text
from examples.retail.dataset import REVISION
from examples.retail.dataset import trace as dialogue

BASE = f"https://raw.githubusercontent.com/THU-KEG/TrajDebug/{REVISION}/"
ENVIRONMENTS = {"alfworld": 59, "webshop": 20}
TEAMS = {"algorithm_generated": 94, "handcrafted": 40}
CUSTOMERS = {"airline_new": 31, "retail_new": 29}


def key(path):
    return sha256(path.encode()).hexdigest()


def customers(domain):
    prefix = domain.removesuffix("_new") + "_failed_"
    for line in Path(__file__).with_name("customers.txt").read_text().splitlines():
        group, checksum, name = line.split()
        if Path(name).name.startswith(prefix):
            yield group, checksum, name


def inputs(folder, domain):
    if domain in CUSTOMERS:
        for _, checksum, name in customers(domain):
            yield name, checksum, folder / domain / "source" / f"{key(name)}.json"
        return
    filename = "teams.txt" if domain in TEAMS else "sources.txt"
    paths = Path(__file__).with_name(filename).read_text().splitlines()
    pairs = (line.split(maxsplit=1) for line in paths)
    for checksum, name in pairs:
        if name.split("/")[2] == domain:
            yield name, checksum, folder / domain / "source" / f"{key(name)}.json"


def read_file(entry):
    name, checksum, path = entry
    if path.exists():
        raw = path.read_bytes()
    else:
        with urlopen(BASE + quote(name), timeout=40) as response:
            raw = response.read()
    if sha256(raw).hexdigest() != checksum:
        raise ValueError(f"Изменился файл {name}")
    if not path.exists():
        write_text(path, raw.decode("utf-8"))
    return json.loads(raw)


def trace(entry):
    raw = read_file(entry)
    messages = raw["messages"]
    if entry[0].startswith("data/trajerrbench/"):
        return dialogue(key(entry[0]), messages)
    team = entry[0].startswith("data/whoandwhen/")
    steps = [{"name": m["role"], "input": {"author": m["name"]} if team else None,
              "output": m["content"]} for m in messages]
    if team:
        query = raw["metadata"]["task_description"]
    else:
        query = next(m["content"] for m in messages if m["role"] == "user")
    final = next((m["content"] for m in reversed(messages) if m["role"] == "assistant"), "")
    return {"trace_id": key(entry[0]), "query": query, "steps": steps, "final": final}


def select(folder, domain):
    (folder / domain / "source").mkdir(parents=True, exist_ok=True)
    # Одна и та же задача встречается в запусках нескольких моделей.
    with ThreadPoolExecutor(4) as pool:
        rows = sorted(pool.map(trace, inputs(folder, domain)), key=lambda row: row["trace_id"])
    if domain not in ENVIRONMENTS:
        if len(rows) != (TEAMS | CUSTOMERS)[domain]:
            raise ValueError(f"Изменился список вопросов {domain}")
        return rows
    tasks = {}
    for row in rows:
        query = row["query"]
        marker = "Your task is:"
        task = query.partition(marker)[2].partition("\n")[0].strip()
        if query.count(marker) != 1 or not task:
            raise ValueError(f"Не удалось выделить задание {row['trace_id']}")
        tasks.setdefault(task, row)
    if len(tasks) != ENVIRONMENTS[domain]:
        raise ValueError(f"Изменился состав заданий {domain}")
    return list(tasks.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--teams", action="store_const", dest="domains", const=TEAMS, help="Взять Who&When")
    group.add_argument("--customers", action="store_const", dest="domains", const=CUSTOMERS,
                       help="Взять диалоги других моделей с новыми клиентами")
    args = parser.parse_args()
    for domain in args.domains or ENVIRONMENTS:
        rows = select(args.folder, domain)
        out = args.folder / domain / "selected.jsonl"
        write_text(out, "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))
        print(domain, len(rows))


if __name__ == "__main__":
    main()
