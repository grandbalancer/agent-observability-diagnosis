"""Сверить результаты пакетного разбора с независимой разметкой команды."""

import argparse
import json
from pathlib import Path

from .common import jsonl


def index_by_trace(rows):
    result = {}
    for row in rows:
        key = row["trace_id"]
        if not isinstance(key, str) or not key.strip() or key in result:
            raise ValueError("Нужен один результат на каждый непустой trace_id")
        result[key] = row
    return result


def signals(failed, passed, alerts):
    detected = len(alerts & failed)
    false_alerts = len(alerts & passed)
    return {
        "detected": detected,
        "missed": len(failed) - detected,
        "false_alerts": false_alerts,
        "recall": detected / len(failed) if failed else None,
        "false_alert_rate": false_alerts / len(passed) if passed else None,
        "precision": detected / len(alerts) if alerts else None,
    }


def validate_pair(label, row):
    if type(label["failed"]) is not bool:
        raise ValueError("В failed укажите true или false")
    for step in [label.get("root_step"), row["root_step"]]:
        if step is not None and (type(step) is not int or step < 1):
            raise ValueError("Номера шагов начинаются с единицы")
    if row["status"] not in {"probable", "confirmed", "unresolved"}:
        raise ValueError("Неизвестный статус диагноза")
    no_failure = row.get("failure_type") == "none"
    if no_failure and row["status"] != "probable":
        raise ValueError("Вывод «сбой не найден» допускает только статус probable")
    if (row["root_step"] is None) != (row["status"] == "unresolved" or no_failure):
        raise ValueError("Статус диагноза не соответствует выбранному шагу")
    category = label.get("failure_type")
    if category is not None and (not isinstance(category, str) or not category.strip()):
        raise ValueError("В failure_type укажите код сбоя")
    if not label["failed"] and (label.get("root_step") or category):
        raise ValueError("Успешному запуску приписали причину сбоя")


def score(labels, predictions):
    expected, actual = index_by_trace(labels), index_by_trace(predictions)
    if not expected or expected.keys() != actual.keys():
        raise ValueError("Нужна разметка и прогноз для одних и тех же запусков")
    failed, alerts = set(), set()
    steps, categories = [], []
    for key, label in expected.items():
        row = actual[key]
        validate_pair(label, row)
        if label["failed"]:
            failed.add(key)
        if row["root_step"] is not None:
            alerts.add(key)
        if label.get("root_step") is not None:
            steps.append(row["root_step"] == label["root_step"])
        if label.get("failure_type") is not None:
            categories.append(row["failure_type"] == label["failure_type"])
    passed = expected.keys() - failed
    result = {"failed": len(failed), "passed": len(passed), **signals(failed, passed, alerts)}
    for name, matches in [("step", steps), ("category", categories)]:
        if matches:
            result[name] = {"labeled": len(matches), "exact": sum(matches), "accuracy": sum(matches) / len(matches)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels", type=Path, required=True)
    parser.add_argument("--predictions", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(score(jsonl(args.labels), jsonl(args.predictions)), indent=2))
    except (OSError, TypeError, ValueError, KeyError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
