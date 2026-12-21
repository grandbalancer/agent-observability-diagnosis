"""Сопоставляем диагноз с исходом поиска. Первый неверный шаг в архиве неизвестен."""

import argparse
import csv
import json
from pathlib import Path

from benchmarks.harness.common import ROOT, jsonl, sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--cases", type=Path, default=ROOT / "benchmarks/junkie/measurements/full-02/cases.csv")
    args = parser.parse_args()
    with args.cases.open(encoding="utf-8") as stream:
        success = {row["id"]: row["ok"] == "True" for row in csv.DictReader(stream)}
    rows = jsonl(args.predictions)
    signals = {r["trace_id"].rsplit("/", 1)[-1]: r["root_step"] is not None for r in rows}
    if signals.keys() != success.keys() or len(rows) != len(success):
        parser.error("Нужен один прогноз на каждый исходный запрос")
    print(json.dumps({
        "predictions_sha256": sha256(args.predictions.read_bytes()),
        "failed": len(rows) - sum(success.values()),
        "signals_on_failed": sum(signals[k] for k in success if not success[k]),
        "passed": sum(success.values()),
        "signals_on_passed": sum(signals[k] for k in success if success[k]),
    }, indent=2))


if __name__ == "__main__":
    main()
