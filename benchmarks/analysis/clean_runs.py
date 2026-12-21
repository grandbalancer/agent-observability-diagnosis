"""Отметить кейсы holdout, где чистый junkie-ref не проходит эталон Junkie.

Для них стенд строит эталонный чистый запуск (benchmarks/harness/holdout_agent.py). Решение принимается до прогона
диагноста по одному правилу: проблемы check_agent у чистого запуска без поломки. Команда дописывает в
файл holdout поля clean_run и clean_issues, остальные поля не меняются.
"""
import argparse
import json
from pathlib import Path

from benchmarks.harness.agent import JunkieRef
from benchmarks.harness.common import AGENT_EVAL, SERVICE_EVAL, jsonl, load_agent_inputs
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.preflight import check_agent


def mark(cases, agent):
    gold = {row["id"]: row for row in jsonl(AGENT_EVAL / "dev.jsonl")}
    result = []
    for case in cases:
        row = gold[case["agent_case"]["junkie_id"]]
        request = load_agent_inputs(row)
        trace, _ = agent.run(request)
        issues = check_agent(trace, row, agent.fixtures[request["fixture_id"]])
        case = {k: v for k, v in case.items() if k not in ("clean_run", "clean_issues")}
        if issues:
            case |= {"clean_run": "junkie_gold", "clean_issues": issues}
        result.append(case)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=SERVICE_EVAL / "holdout" / "holdout-1.4.jsonl")
    parser.add_argument("--junkie", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    rows = mark(jsonl(args.cases), JunkieRef(Corpus(args.junkie, args.cache)))
    args.cases.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    marked = [r["id"] for r in rows if r.get("clean_run")]
    print(f"Эталонный чистый запуск: {len(marked)} из {len(rows)} — {', '.join(marked)}")


if __name__ == "__main__":
    main()
