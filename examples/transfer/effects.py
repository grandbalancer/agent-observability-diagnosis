"""Проверка результата после локального изменения вызовов."""

import argparse
import json
from pathlib import Path

from diagnose.common import jsonl


def counts(rows):
    failures = changes = passed = review = 0
    for row in rows:
        trial = row["replay"]
        if trial["baseline"] != "matched":
            raise ValueError(f"Не совпал исходный запуск {row['trace_id']}")
        if all(trial["checks_before"].values()):
            continue
        failures += 1
        if "checks_after" in trial:
            changes += 1
            if all(trial["checks_after"].values()):
                passed += 1
                review += bool(trial.get("review_final"))
    return {"total": len(rows), "failed": failures, "tested": changes, "passed_after": passed,
            "same_answer_changed_state": review}


def summarize(path):
    rows = jsonl(path)
    unique = {}
    for row in rows:
        key = row["model_key"]
        if not key or unique.setdefault(key, row)["replay"] != row["replay"]:
            raise ValueError("Вход модели отсутствует или одинаковые входы дали разные результаты")
    return {"all": counts(rows), "unique_inputs": counts(unique.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.predictions), indent=2))
