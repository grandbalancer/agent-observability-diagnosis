"""Сверка двух версий Junkie на новых вопросах с одними ответами модели."""
import argparse
import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from check_fix import PATCHED, apply_patch, read
from contrast import runner
from public_source import CODE, DIGEST


def predict(root, data, patched, work):
    sessions = read(data / "requests.jsonl")
    calls = read(data / "decisions.jsonl")
    records = [dict(session=s, run={"git_commit": CODE}) for s in sessions]
    if patched:
        apply_patch(root, work)
        run = runner(work, records, expected_digest=PATCHED)
    else:
        run = runner(root, records, expected_digest=DIGEST)

    for record, saved in zip(records, calls, strict=True):
        case = record["session"]["id"]
        if case != saved["id"]:
            raise ValueError("Не совпали запросы " + case)
        result = run(record, saved["steps"])
        if result["status"] != "ok":
            raise ValueError("Не удалось повторить " + case)
        row = {k: result[k] for k in ("action", "result_doc_ids")}
        n = len(result["trace"]["model_steps"])
        if not patched and (row != saved["original"] or n != len(saved["steps"])):
            raise ValueError("Не совпал исходный ответ " + case)
        print(json.dumps(dict(id=case, calls=n, **row), ensure_ascii=False))


def passed(row, label):
    expected = label["relevant_doc_ids"]
    return row["action"] == label["action"] and (not expected or bool(set(expected) & set(row["result_doc_ids"][:5])))


def score(data, folder):
    before, after = [read(folder / f"{version}.jsonl") for version in ("original", "patched")]
    labels = read(data / "labels.jsonl")
    results = {"runs": len(labels), "before": 0, "after": 0, "restored": [], "regressed": [], "changed": []}
    groups = Counter()
    ids = [r["id"] for r in read(data / "requests.jsonl")]
    if len(set(ids)) != len(ids) or ids != [r["id"] for r in labels]:
        raise ValueError("Неполная разметка")
    for a, b, label in zip(before, after, labels, strict=True):
        case = label["id"]
        if case != a["id"] or case != b["id"]:
            raise ValueError("Не совпали ID запросов " + case)
        x, y = passed(a, label), passed(b, label)
        results["before"] += x
        results["after"] += y
        groups[label["group"]] += 1
        if x != y:
            results["restored" if y else "regressed"].append(case)
        if a != b:
            results["changed"].append(case)
    results["groups"] = groups
    results["calls"] = [sum(r["calls"] for r in rows) for rows in (before, after)]
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parents[1] / "data/patch")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--patched", action="store_true")
    mode.add_argument("--score", type=Path)
    args = parser.parse_args()
    if args.score:
        score(args.data, args.score)
    else:
        with TemporaryDirectory() as tmp:
            predict(args.root, args.data, args.patched, Path(tmp))
