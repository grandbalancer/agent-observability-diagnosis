"""Изменить один аргумент плана и пройти оставшиеся шаги реального агента."""

import argparse
import json
from pathlib import Path

from benchmarks.harness.common import jsonl, write_json
from .collect import collect
from .engine import Engine, RecordedClient
from .traces import read

DATA = Path(__file__).parent / "data/new"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("code", "corpus", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    for case in jsonl(DATA / "faults.jsonl"):
        path = DATA / "traces" / (case["id"] + ".json")
        trace = read(path)
        changed = engine.run(trace, case["change"])
        client = RecordedClient(trace["model_steps"], case["change"])
        data = json.loads(path.read_bytes())
        data["run"]["run_id"] += "-2"
        data["row"] = collect(engine, client, data["session"])
        dest = args.out / path.name
        write_json(dest, data)
        if engine.run(read(dest)) != changed:
            raise ValueError(f"Не воспроизвелась подстановка {case['id']}")
        print(case["id"], changed["action"], flush=True)


if __name__ == "__main__":
    main()
