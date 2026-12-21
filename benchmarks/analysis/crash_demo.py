"""Падение диагноста в телеметрии: H24 на правиле до исправления 3.6.

После исправления H24 больше не падает, а сохранённые журналы holdout сняты до появления
спана `diagnosis_error`. Скрипт берёт правило наблюдений `observe` из тега `kt4-logic-freeze`,
подменяет им текущее и запускает обычный харнесс на H24 с телеметрией. Остальной код — текущий.

    python -m benchmarks.analysis.crash_demo --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out .venv/h24-crash
    python -m benchmarks.analysis.pack .venv/h24-crash benchmarks/analysis/logs/h24-crash.jsonl.gz
"""
import argparse
import subprocess
import sys
import types
from pathlib import Path

from benchmarks.harness.adapters import junkie_ref
from benchmarks.harness.common import ROOT

TAG = "kt4-logic-freeze"
RULE = "kt3/adapters/junkie_ref.py"


def frozen_observe():
    source = subprocess.run(["git", "show", f"{TAG}:{RULE}"], cwd=ROOT, check=True,
                            capture_output=True, text=True).stdout
    module = types.ModuleType("benchmarks.harness.adapters._junkie_ref_frozen")
    module.__package__ = "benchmarks.harness.adapters"
    # Имя файла с тегом: место падения в спане покажет, что упало именно замороженное правило.
    exec(compile(source, str(ROOT / f"{RULE}@{TAG}"), "exec"), module.__dict__)
    return module.observe


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--junkie", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    junkie_ref.Sandbox.observe = staticmethod(frozen_observe())
    from benchmarks.harness import run
    sys.argv = ["benchmarks.harness.run", "--junkie", str(args.junkie), "--out", str(args.out), "--mode", "ablation",
                "--repeats", "3", "--suite", "holdout", "--case", "H24", "--telemetry", "h24-crash",
                "--cases-file", str(ROOT / "benchmarks/datasets/service_eval/holdout/holdout-1.4.jsonl"),
                "--evidence-checks", str(ROOT / "benchmarks/datasets/service_eval/holdout/evidence_checks.jsonl")]
    if args.cache:
        sys.argv += ["--cache", str(args.cache)]
    run.main()


if __name__ == "__main__":
    main()
