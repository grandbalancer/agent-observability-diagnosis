"""Оценка исходной выдачи и завершённых повторов после записи диагнозов."""

import argparse
import csv
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from benchmarks.harness.common import AGENT_EVAL, ROOT, jsonl, sha256, write_json
from benchmarks.analysis.real_junkie import archive_bytes
from .complaints import proposal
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
            change = proposal(report)
            row["proposal"] = change["kind"] if change else None
            row["after"] = passes(change["after"], labels[case]) if change else None
            evidence = next((f["evidence"] for f in report["findings"]
                             if f["step"] == row["root_step"] and f["status"] == "probable"), {})
            candidate = evidence.get("candidate") or evidence.get("doc_id")
            row["candidate"] = candidate
            row["relevant"] = candidate in labels[case]["relevant_doc_ids"] if candidate else None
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
            "passed": sum(r["after"] if r["proposal"] else r["ok"] for r in rows),
        }
        stats["candidate"] = {
            "named": [r["id"] for r in rows if r["candidate"]],
            "relevant": [r["id"] for r in rows if r["relevant"]],
        }
    if "exact" in rows[0]:
        stats["exact"] = summarize(rows, "exact", "exact_trials", "inexact_trials")
    write_json(folder / "summary.json", stats)
    print(folder.name, stats)


def complaints(folder):
    labels = {r["id"]: r["expected"] for r in jsonl(AGENT_EVAL / "dev.jsonl")}
    original = {r["trace_id"]: r["final"] for r in jsonl(ROOT / "benchmarks/analysis/junkie/traces.jsonl")}
    predictions = jsonl(folder / "predictions.jsonl")
    ids = [row["report"]["trace_id"] for row in predictions]
    if len(ids) != len(original) or set(ids) != original.keys():
        raise ValueError("Нужны те же исходные жалобы")
    rows = []
    for item in predictions:
        report = item["report"]
        trace_id = report["trace_id"]
        case = trace_id.split("/")[-1]
        expected = labels[case]
        change = proposal(report)
        search = report.get("search", {})
        after = search.get("after")
        relevant = set(expected["relevant_doc_ids"])
        rows.append(dict(
            id=case, original_ok=passes(original[trace_id], expected), baseline=item["baseline"],
            step=report["root_step"], scope="search" if search else "agent",
            change=change["kind"] if change else search.get("kind"),
            after_ok=passes(change["after"], expected) if change else None,
            tool_hit=bool(relevant.intersection(after["result_doc_ids"][:5])) if after else None,
        ))
    with (folder / "cases.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def history(folder):
    from .history import MODES

    labels = {r["id"]: r["expected"] for r in jsonl(AGENT_EVAL / "dev.jsonl")}
    for group in ("reserve", "transfer"):
        labels.update({r["id"]: r for r in jsonl(DATA / group / "labels.jsonl")})
    calls = jsonl(DATA / "history.jsonl")
    predictions = jsonl(folder / "predictions.jsonl")
    if [r["id"] for r in predictions] != [r["id"] for r in calls]:
        raise ValueError("Выборки запросов и ответов не совпали")
    results = {}
    for row in predictions:
        case, mode, repeat = row["id"].split("/")[-3:]
        attempts = results.setdefault(case, {m: {} for m in MODES})[mode]
        if repeat in attempts:
            raise ValueError("Повторяется запуск " + row["id"])
        attempts[repeat] = passes(row, labels[case])
    with (folder / "cases.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", *MODES])
        for case, modes in results.items():
            if not all(set(runs) == {"1", "2", "3"} for runs in modes.values()):
                raise ValueError("Не хватает повторов для " + case)
            writer.writerow([case, *(sum(modes[m].values()) for m in MODES)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--archives", type=Path)
    source.add_argument("--labels", type=Path)
    source.add_argument("--complaints", action="store_true")
    source.add_argument("--history", action="store_true")
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--first", action="store_true", help="Для архивных наборов также оценить одну рекомендацию")
    args = parser.parse_args()
    if args.history:
        return history(args.results)
    if args.complaints:
        return complaints(args.results)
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
    evaluate(args.results / "full-02", labels, reference, first=args.first)
    for name in ("new", "injected", "control"):
        source = "new" if name == "injected" else name
        labels = {r["id"]: r for r in jsonl(DATA / source / "labels.jsonl")}
        evaluate(args.results / name, labels, first=args.first)


if __name__ == "__main__":
    main()
