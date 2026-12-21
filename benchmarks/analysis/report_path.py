"""Полнота ссылок до и после добавления пути документов в отчёт."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

from benchmarks.harness.adapters.junkie_path import with_document_path
from benchmarks.harness.common import jsonl
from benchmarks.harness.score import consensus, render, score
from benchmarks.harness.suite import case_file, run_id
from benchmarks.analysis.check_source import checked, rows


def compare(folder, reports=None):
    summary = json.loads((folder / "summary.json").read_bytes())
    hashes = json.loads(checked(folder / "trace-hashes.json", summary["trace_manifest_sha256"]))
    preflight = {r["id"]: r for r in json.loads((folder / "preflight.json").read_bytes()) if r["admitted"]}
    predictions = defaultdict(list)
    for row in jsonl(folder / "predictions.jsonl"):
        if row["mode"] == "service":
            predictions[row["id"]].append(row)
    if reports:
        (reports / folder.name).mkdir(parents=True, exist_ok=True)
    original, updated = [], []
    for case in rows(case_file(summary), summary["service_dev_sha256"]):
        key = case["id"]
        if key not in preflight:
            continue
        trace = json.loads(checked(folder / "traces" / f"{key}.json", hashes[key]))
        before = predictions[key]
        after = [with_document_path(report, trace) for report in before]
        if reports:
            (reports / folder.name / f"{key}.md").write_text(render(consensus(after)), encoding="utf-8")
        checks = json.loads((folder / "evidence-checks" / f"{key}.json").read_bytes())
        facts = [c["passed"] for c in checks]
        original.append((case, before, trace, preflight[key], facts))
        updated.append((case, after, trace, preflight[key], facts))
    old = score(original, summary["repeats"])
    new = score(updated, summary["repeats"])
    if old != summary["dev"]["service"]["consensus"]:
        raise ValueError(f"{folder.name}. Исходный прогон не совпал со сводкой")
    fields = ("M7_resolved", "M7_required", "M7_case")
    if any(old[k] != new[k] for k in old if k not in fields):
        raise ValueError(f"{folder.name}. Изменилось что-то кроме ссылок")
    return {k: {"before": old[k], "after": new[k]} for k in fields}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    parser.add_argument("--reports", type=Path)
    args = parser.parse_args()
    result = {run_id(run.name): compare(run, args.reports) for run in args.runs}
    print(json.dumps(result, ensure_ascii=False, indent=2))
