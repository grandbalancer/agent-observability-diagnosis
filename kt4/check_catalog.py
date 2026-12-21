"""Выбор файла в отдельных каталогах без разметки в запросе."""
import csv
import sys
from pathlib import Path

from kt3.adapters.junkie_reference import eligible_documents, file_candidates
from kt3.common import jsonl


def choose(query, catalog):
    candidates = file_candidates(query, catalog)
    if candidates is None or len(candidates) > 1:
        return "ambiguous"
    return candidates[0] if candidates else "no_result"


def main():
    rows = jsonl(Path(__file__).with_name("catalog") / "cases.jsonl")
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["id", "expected", "choice", "correct", "access_error"])
    for row in rows:
        trace = {"metadata": {"user_id": "user_a"}}
        allowed = eligible_documents(trace, row["source"], {})
        choice = choose(row["query"], allowed)
        expected = row["expected"]
        refused = choice in {"ambiguous", "no_result"}
        correct = refused if expected == "ambiguous" else choice == expected
        output.writerow([row["id"], expected, choice, int(correct), int(not refused and choice not in allowed)])


if __name__ == "__main__":
    main()
