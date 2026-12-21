"""Оценка конечного действия и наличия нужного документа в первой пятёрке."""

import argparse
import csv
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from benchmarks.harness.common import jsonl, sha256, write_json
from benchmarks.analysis.real_junkie import archive_bytes

DATA = Path(__file__).parent / "data/new"


def passes(row, expected):
    if row["action"] != expected["action"]:
        return False
    expected_ids = set(expected["relevant_doc_ids"])
    return not expected_ids or bool(expected_ids.intersection(row["result_doc_ids"][:5]))


def exact(row, expected):
    return (row["action"] == expected["action"]
            and sorted(row["result_doc_ids"]) == sorted(expected["relevant_doc_ids"]))


def score(folder, labels, reference=None):
    source = folder / "predictions.jsonl"
    predictions = jsonl(source)
    if len(predictions) != len(labels) or {r["id"] for r in predictions} != set(labels):
        raise ValueError("Состав запусков отличается от набора оценки")
    rows = []
    for record in predictions:
        case, report = record["id"], record["report"]
        before, after = report["before"], report["after"]
        ok = passes(before, labels[case])
        if reference and ok != reference[case]:
            raise ValueError(f"Расхождение с оценщиком Junkie на {case}")
        rows.append({
            "id": case, "ok": ok, "original": record["original_step"], "trace": record["trace_step"],
            "rules": record["rules_step"], "sol": record["model_step"], "diagnosis": report["root_step"],
            "probe": report["rule"], "effect": report["effect"],
            "after_ok": passes(after, labels[case]) if after else None,
        })
        if reference is None:
            rows[-1]["exact"] = exact(before, labels[case])
            rows[-1]["after_exact"] = exact(after, labels[case]) if after else None
    with (folder / "cases.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    stats = {"n": len(rows), "predictions_sha256": sha256(source.read_bytes())}
    for key, ok in (("passed", True), ("failed", False)):
        group = [r for r in rows if r["ok"] == ok]
        stats[key] = {
            "n": len(group),
            "steps": {name: sum(r[name] not in ("unknown", None) for r in group)
                      for name in ("original", "trace", "rules", "sol", "diagnosis")},
            "attempted": sum(bool(r["probe"]) for r in group),
            "completed": sum(r["after_ok"] is not None for r in group),
            "unchanged": sum(r["effect"] == "unchanged" for r in group),
            "flipped": [r["id"] for r in group if r["after_ok"] == (not ok)],
            "localized": [r["id"] for r in group if r["diagnosis"]],
        }
    if reference is None:
        stats["exact"] = {
            "passed": sum(r["exact"] for r in rows),
            "restored": [r["id"] for r in rows if not r["exact"] and r["after_exact"]],
            "localized": [r["id"] for r in rows if not r["exact"] and r["diagnosis"]],
        }
    write_json(folder / "summary.json", stats)
    print(folder.name, stats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, required=True)
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    with ZipFile(BytesIO(archive_bytes("full-02", args.archives))) as archive:
        rows = map(json.loads, archive.read("junkie/cases.jsonl").splitlines())
        labels = {r["id"]: r["expected"] for r in rows if r["fixture_id"] == "base"}
        cases = json.loads(archive.read("junkie/report.json"))["cases"]
        reference = {key: all(cases[key]["metrics"][k]["value"] != 0 for k in ("ActionAccuracy", "HitRate@5"))
                     for key in labels}
    score(args.results / "full-02", labels, reference)
    labels = {r["id"]: r for r in jsonl(DATA / "labels.jsonl")}
    score(args.results / "new", labels)
    score(args.results / "injected", labels)


if __name__ == "__main__":
    main()
