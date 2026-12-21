"""Проверка результата подстановки по эталону агента после завершения диагностики."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from benchmarks.harness.common import json_bytes, jsonl, sha256
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.preflight import check_agent, complaint_visible
from benchmarks.harness.score import consensus, remaining_failures
from benchmarks.harness.suite import agent_file, agent_request, case_file, make_agent, make_sandbox, run_id
from benchmarks.analysis.check_source import rows


def check_effect(agent, case, query, report, summary):
    request = agent_request(case, query)
    docs = agent.fixtures[request["fixture_id"]]
    sandbox = make_sandbox(agent, request, case, summary)
    clean, _ = agent.run(request)
    change = report["replay"][-1]
    result = sandbox.replay(change["overrides"])
    saved = [run for run in report["replay_runs"] if run.get("phase", "confirmation") == "confirmation"
             and run["substitutions"] == change["steps"]]
    digest = sha256(json_bytes(result["final"]))
    if not saved or any(run["final_sha256"] != digest for run in saved):
        raise ValueError(f"{case['id']}. Итог повтора не совпал с журналом")
    if check_agent(clean, query, docs):
        raise ValueError(f"{case['id']}. Исправный агент не прошёл проверку")
    return {
        "id": case["id"],
        "remaining_failures": remaining_failures(report),
        "same_final": clean["final"] == result["final"],
        "symptom_remains": complaint_visible(case["symptom_group"], clean, result, query, docs),
        "agent_issues": check_agent(result, query, docs),
    }


def check(folder, corpus):
    summary = json.loads((folder / "summary.json").read_bytes())
    if corpus.digest != summary["corpus_sha256"]:
        raise ValueError("Корпус не совпал с исходным")
    agent = make_agent(corpus, summary["suite"])
    cases = {c["id"]: c for c in rows(case_file(summary), summary["service_dev_sha256"])}
    queries = {q["id"]: q for q in rows(agent_file(summary), summary["agent_dev_sha256"])}
    groups = defaultdict(list)
    for row in jsonl(folder / "predictions.jsonl"):
        if row["mode"] == "service":
            groups[row["id"]].append(row)
    if len(groups) != summary["preflight"]["admitted"] or any(len(g) != summary["repeats"] for g in groups.values()):
        raise ValueError(f"{folder.name}. Неполный набор повторов")
    checks = []
    for key, group in sorted(groups.items()):
        report = consensus(group)
        if report["status"] == "confirmed":
            case = cases[key]
            query = queries[case["agent_case"]["junkie_id"]]
            checks.append(check_effect(agent, case, query, report, summary))
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    parser.add_argument("--junkie", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    source = Corpus(args.junkie, args.cache)
    print(json.dumps({run_id(run.name): check(run, source) for run in args.runs}, ensure_ascii=False, indent=2))
