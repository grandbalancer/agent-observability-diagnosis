"""Сопоставление прогнозов первого расхождения с независимым ключом."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

STEPS = {
    "build_parse_prompt": "query",
    "parse_query": "query",
    "search_arguments": "search_arguments",
    "search_documents": "search_documents",
    "build_answer_prompt": "answer",
    "choose": "answer",
    "answer": "answer",
}


def indexed(path: Path, field: str) -> dict:
    rows = {}
    for line in path.read_bytes().splitlines():
        row = json.loads(line)
        uid = row[field].rsplit("/", 1)[-1] if field == "trace_id" else row[field]
        if not uid.strip() or "/" in uid or uid in rows:
            raise ValueError(f"Недопустимый или повторный ID {uid!r} в {path.name}")
        rows[uid] = row
    if not rows:
        raise ValueError(f"Пустой файл {path.name}")
    return rows


def prediction(row: dict) -> str:
    if row["status"] == "different":
        return STEPS[row["step"]]
    return {"matched": "none", "unavailable": "unavailable"}[row["status"]]


def verify(folder: Path, predictions: dict, labels: dict):
    if {p.stem for p in folder.glob("*.json")} != labels.keys():
        raise ValueError("Состав каталога записей не совпадает с ключом")
    for uid, label in labels.items():
        raw = (folder / f"{uid}.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != label["sha256"]:
            raise ValueError(f"Не совпал SHA-256 записи {uid}")
        trace = json.loads(raw)
        full_id = f"{trace['run']['run_id']}/{uid}"
        if predictions[uid]["trace_id"] != full_id or trace["session"]["id"] != uid or trace["row"]["id"] != uid:
            raise ValueError(f"Не совпал ID записи {uid}")


def summarize(pairs: list, control: bool = False) -> dict:
    total = len(pairs)
    predicted = Counter(p for _, p in pairs)
    result = {"total": total, "unavailable": predicted["unavailable"], "matched": predicted["none"]}
    if control:
        alarms = total - predicted["none"] - predicted["unavailable"]
        return dict(result, false_alarms=alarms, false_alarm_rate=alarms / total if total else None)
    correct = sum(expected == p for expected, p in pairs)
    by_step = {s: Counter(p for expected, p in pairs if expected == s) for s in sorted(set(STEPS.values()))}
    return dict(result, correct=correct, accuracy=correct / total if total else None, by_step=by_step)


def score(predictions: dict, labels: dict, traces: Path | None) -> dict:
    if predictions.keys() != labels.keys():
        missing = len(labels.keys() - predictions.keys())
        extra = len(predictions.keys() - labels.keys())
        raise ValueError(f"Не хватает {missing} прогнозов, лишних {extra}")
    if traces:
        verify(traces, predictions, labels)
    groups = {"changed": [], "unchanged": [], "control": []}
    for uid, label in labels.items():
        step = label["step"]
        if step not in {*STEPS.values(), "none"} or type(label["changed"]) is not bool:
            raise ValueError(f"Некорректная метка {uid}")
        group = "changed" if label["changed"] else "unchanged"
        if step == "none":
            if label["changed"]:
                raise ValueError(f"Контроль {uid} отмечен как изменённый")
            group = "control"
        groups[group].append((step, prediction(predictions[uid])))
    report = {"total": len(labels), "verified_sha256": len(labels) if traces else 0}
    for name, pairs in groups.items():
        report[name] = summarize(pairs, name == "control")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("labels", type=Path)
    parser.add_argument("--traces", type=Path)
    args = parser.parse_args()
    try:
        result = score(indexed(args.predictions, "trace_id"), indexed(args.labels, "id"), args.traces)
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
