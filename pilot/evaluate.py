"""Оценка исходной выдачи и завершённых повторов после записи диагнозов."""

import argparse
import csv
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from kt3.common import jsonl, sha256, write_json
from kt4.real_junkie import archive_bytes
from .score import exact, passes

DATA = Path(__file__).parent / "data"


def outcomes(report, expected, check):
    passed, failed = [], []
    for trial in report["trials"]:
        if trial.get("scope") == "candidates" or trial.get("after") is None:
            continue
        group = passed if check(trial["after"], expected) else failed
        group.append(trial["kind"])
    return check(report["before"], expected), " ".join(passed), " ".join(failed)


def summarize(rows, key, successes, misses):
    def group(matches):
        ids = [r["id"] for r in matches]
        return {"n": len(ids), "ids": ids}

    passed = [r for r in rows if r[key]]
    failed = [r for r in rows if not r[key]]
    return {
        "passed": len(passed),
        "failed": group(failed),
        "step_coverage": group(r for r in failed if r["root_step"]),
        "false_signals": group(r for r in passed if r["root_step"]),
        "restored": group(r for r in failed if r[successes]),
        "regressed": group(r for r in passed if r[misses]),
    }


def evaluate(folder, labels, reference=None, first=False):
    source = folder / "predictions.jsonl"
    predictions = jsonl(source)
    if len(predictions) != len(labels) or {r["id"] for r in predictions} != set(labels):
        raise ValueError(f"Состав прогнозов и разметки не совпал в {folder.name}")
    rows = []
    for record in predictions:
        case, report = record["id"], record["report"]
        row = {"id": case, "status": report["status"], "root_step": report["root_step"]}
        row["ok"], row["passed_trials"], row["failed_trials"] = outcomes(report, labels[case], passes)
        if first:
            from .complaints import proposal

            change = proposal(report)
            row["proposal"] = change["kind"] if change else None
            row["after"] = passes(change["after"], labels[case]) if change else None
        if reference is not None and row["ok"] != reference[case]:
            raise ValueError(f"Расхождение с оценщиком Junkie в {case}")
        if folder.name in {"new", "injected"}:
            row["exact"], row["exact_trials"], row["inexact_trials"] = outcomes(report, labels[case], exact)
        rows.append(row)

    with (folder / "cases.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    stats = {"n": len(rows), "predictions_sha256": sha256(source.read_bytes())}
    stats.update(summarize(rows, "ok", "passed_trials", "failed_trials"))
    if first:
        stats["first_change"] = {
            "evaluated": [r["id"] for r in rows if r["proposal"]],
            "restored": [r["id"] for r in rows if not r["ok"] and r["after"]],
            "regressed": [r["id"] for r in rows if r["ok"] and r["after"] is False],
        }
    if "exact" in rows[0]:
        stats["exact"] = summarize(rows, "exact", "exact_trials", "inexact_trials")
    write_json(folder / "summary.json", stats)
    print(folder.name, stats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--archives", type=Path)
    source.add_argument("--labels", type=Path)
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    if args.labels:
        labels = jsonl(args.labels)
        indexed = {row["id"]: row for row in labels}
        if len(indexed) != len(labels):
            parser.error("Повторяются ID в разметке")
        return evaluate(args.results, indexed, first=True)
    with ZipFile(BytesIO(archive_bytes("full-02", args.archives))) as archive:
        cases = map(json.loads, archive.read("junkie/cases.jsonl").splitlines())
        labels = {c["id"]: c["expected"] for c in cases if c["fixture_id"] == "base"}
        scores = json.loads(archive.read("junkie/report.json"))["cases"]
        reference = {case: all(scores[case]["metrics"][k]["value"] != 0
                               for k in ("ActionAccuracy", "HitRate@5")) for case in labels}
    evaluate(args.results / "full-02", labels, reference)
    for name in ("new", "injected", "control"):
        source = "new" if name == "injected" else name
        labels = {r["id"]: r for r in jsonl(DATA / source / "labels.jsonl")}
        evaluate(args.results / name, labels)


if __name__ == "__main__":
    main()
