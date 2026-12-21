"""Выбор файла по запросу. Жалобу и разметку правило не получает."""
import argparse
import csv
import json
import sys
from pathlib import Path

from benchmarks.harness.adapters.junkie_reference import eligible_documents, file_candidates
from benchmarks.harness.common import HARNESS, filename, jsonl


def choose(query, catalog):
    candidates = file_candidates(query, catalog)
    if candidates is None or len(candidates) > 1:
        return "ambiguous"
    return candidates[0] if candidates else "no_result"


def archive_cases():
    path = HARNESS / "results/defense-dev/traces/S01.json"
    data = json.loads(path.read_bytes())
    catalog = eligible_documents(data["trace"], data["source_manifest"], {})
    for key, doc in sorted(catalog.items()):
        name = filename(doc["path"])
        query = f"Найди «{name}»"
        yield key, query, catalog, key
        without = {k: v for k, v in catalog.items() if k != key}
        yield key + "_removed", query, without, "no_result"


def examples():
    trace = {"metadata": {"user_id": "user_a"}}
    for row in jsonl(Path(__file__).with_name("catalog") / "cases.jsonl"):
        allowed = eligible_documents(trace, row["source"], {})
        yield row["id"], row["query"], allowed, row["expected"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", action="store_true")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["id", "expected", "choice", "correct", "access_error"])
    for key, query, catalog, expected in archive_cases() if args.archive else examples():
        choice = choose(query, catalog)
        refused = choice in {"ambiguous", "no_result"}
        correct = refused if expected == "ambiguous" else choice == expected
        output.writerow([key, expected, choice, int(correct), int(not refused and choice not in catalog)])


if __name__ == "__main__":
    main()
