"""Сравнение диагностик по типам сбоев, знакомым задачам и источнику эталона."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from benchmarks.harness.common import SERVICE_EVAL, jsonl
from benchmarks.harness.score import consensus, score
from benchmarks.harness.suite import case_file, run_id
from benchmarks.analysis.check_source import rows
from benchmarks.analysis.escalation import evaluate


def read(file):
    return json.loads(file.read_bytes())


def pair_results(cases, predictions, summary):
    pairs = defaultdict(list)
    for case in cases:
        pairs[case["agent_case"]["junkie_id"]].append(case)
    reports = defaultdict(list)
    for row in predictions:
        reports[row["mode"], row["id"]].append(row)
    results = {}
    for mode in summary["modes"]:
        misses, alarms, refusals = [], [], []
        for request, pair in pairs.items():
            control, fault = sorted(pair, key=lambda x: x["injection"] is not None)
            if control["injection"] or not fault["injection"] or control["complaint"] != fault["complaint"]:
                raise ValueError(f"{request}. Нарушены условия парной проверки")
            good = consensus(reports[mode, control["id"]])["failure_type"]
            if good is None:
                refusals.append(control["id"])
            elif good != "none":
                alarms.append(control["id"])
            bad = consensus(reports[mode, fault["id"]])
            if good != "none" or any(bad[k] != fault["expected"][k] for k in ("failure_type", "root_step")):
                misses.append(request)
        results[mode] = {"n": len(pairs), "correct": len(pairs) - len(misses), "misses": misses,
                         "false_alarms": alarms, "refusals_on_controls": refusals}
    return results


def compare(folder):
    summary = read(folder / "summary.json")
    cases = case_file(summary)
    previous = ["dev.jsonl", "dev15/dev.jsonl", "holdout/holdout-1.4.jsonl"]
    if cases.parent.name == "pairs":
        previous.append("defense/cases.jsonl")
    seen = {c["agent_case"]["junkie_group_id"] for name in previous for c in jsonl(SERVICE_EVAL / name)}
    preflight = {x["id"]: x for x in read(folder / "preflight.json") if x["admitted"]}
    groups = defaultdict(list)
    reports = defaultdict(list)
    predictions = jsonl(folder / "predictions.jsonl")
    for row in predictions:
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
    result = {"groups": results, "escalation": evaluate(folder, cases)}
    if cases.parent.name == "pairs":
        result["pairs"] = pair_results(jsonl(cases), predictions, summary)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    print(json.dumps({run_id(run.name): compare(run) for run in args.runs}, ensure_ascii=False, indent=2))
