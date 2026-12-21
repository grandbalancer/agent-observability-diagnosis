"""Путь разбора по analysis_id или trace_id из журнала JSON Lines."""
import argparse
import gzip
import json
from pathlib import Path


def records(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def restore(path, key, full=False):
    found = False
    for row in records(path):
        if key not in (row["analysis_id"], row["trace_id"]) and not any(
                key == agent["trace_id"] for agent in row["agents"]):
            continue
        found = True
        if full:
            print(json.dumps(row, indent=2, ensure_ascii=False))
            continue
        print(row["analysis_id"], row["trace_id"], row["metadata"]["mode"])
        for i, span in enumerate(row["spans"], 1):
            result = span.get("error") or span["output"]
            print(i, span["name"], json.dumps(result, ensure_ascii=False))
    if not found:
        raise SystemExit(f"В журнале нет {key}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("--log", type=Path, default=Path(__file__).parent / "logs/sol.jsonl.gz")
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    restore(args.log, args.id, args.full)
