"""Сравнение диагностик по типам сбоев, знакомым задачам и источнику эталона."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from kt3.common import SERVICE_EVAL, jsonl
from kt3.score import score
from kt3.suite import case_file
from kt4.check_source import rows
from kt4.escalation import evaluate


def read(file):
    return json.loads(file.read_bytes())


def compare(folder):
    summary = read(folder / "summary.json")
    cases = case_file(summary)
    previous = ["dev.jsonl", "dev15/dev.jsonl", "holdout/holdout-1.4.jsonl"]
    seen = {c["agent_case"]["junkie_group_id"] for name in previous for c in jsonl(SERVICE_EVAL / name)}
    preflight = {x["id"]: x for x in read(folder / "preflight.json") if x["admitted"]}
    groups = defaultdict(list)
    reports = defaultdict(list)
    for row in jsonl(folder / "predictions.jsonl"):
        if row["mode"] == "service":
            reports[row["id"]].append(row)
    for case in rows(cases, summary["service_dev_sha256"]):
        key = case["id"]
        if key not in preflight:
            continue
        trace = read(folder / "traces" / f"{key}.json")
        checks = read(folder / "evidence-checks" / f"{key}.json")
        item = (case, reports[key], trace, preflight[key], [c["passed"] for c in checks])
        groups["all"].append(item)
        groups[case["failure_class"]].append(item)
        new = case["agent_case"]["junkie_group_id"] not in seen
        if new:
            groups["new_group"].append(item)
        if case.get("clean_run") != "junkie_gold":
            groups["no_gold"].append(item)
            if new:
                groups["new_group_no_gold"].append(item)
    results = {}
    for name, items in groups.items():
        metrics = score(items, summary["repeats"])
        if name == "all" and metrics != summary["dev"]["service"]["consensus"]:
            raise ValueError(f"{folder.name}. Метрики разошлись с исходным прогоном")
        results[name] = {"cases": len(items), **{k: metrics[k] for k in ("M1", "M3", "M4", "M6", "M8")}}
    return {"groups": results, "escalation": evaluate(folder, cases)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    print(json.dumps({run.name: compare(run) for run in args.runs}, ensure_ascii=False, indent=2))
