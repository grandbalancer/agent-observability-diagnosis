"""Сопоставить зафиксированные предложения с исходными оценками команды Junkie."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from zipfile import ZipFile


def score(predictions, snapshot):
    with ZipFile(snapshot) as archive:
        scores = json.loads(archive.read("observations.json"))
    passed = {r["id"]: all(r["metrics"][name]["value"] != 0 for name in ("ActionAccuracy", "HitRate@5"))
              for r in scores if r["arm"] == "Junkie" and r["split"] == "dev" and "HitRate@5" in r["metrics"]}
    items = list(map(json.loads, predictions.read_text().splitlines()))
    by_id = {row["trace_id"]: row for row in items}
    if not items or len(by_id) != len(items) or by_id.keys() != passed.keys():
        raise ValueError("Состав прогнозов не совпадает с запусками поиска")
    rows = []
    for row in items:
        if not row["proposal"]:
            continue
        tid = row["trace_id"]
        peers = {c["peer_trace_id"] for c in row["comparisons"]}
        if len(peers) != 2 or any(by_id[p]["observed"] != row["proposal"] for p in peers):
            raise ValueError("Нет двух одинаковых исходов для сравнения")
        outcomes = {passed[p] for p in peers}
        if len(outcomes) != 1:
            raise ValueError("Одинаковую выдачу оценили по-разному")
        changes = [{t["field"] for t in c["tests"] if t["effect"] == "reproduced"} for c in row["comparisons"]]
        common = set.intersection(*changes)
        fields = sorted(common - {None})
        proof = "field" if fields else "decision" if None in common else "unverified"
        rows.append(dict(trace_id=tid, before=passed[tid], alternative=outcomes.pop(), proof=proof,
                         fields=" ".join(fields)))
    print("Ошибок", sum(not passed[key] for key in by_id), "из", len(items))
    print(Counter((r["proof"], r["before"], r["alternative"]) for r in rows))
    with predictions.with_name("cases.csv").open("w", newline="", encoding="utf-8") as file:
        columns = ["trace_id", "before", "alternative", "proof", "fields"]
        writer = csv.DictWriter(file, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    score(args.predictions, args.snapshot)
