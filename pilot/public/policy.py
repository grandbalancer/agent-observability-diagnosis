"""Две независимые проверки планов поиска Junkie и отрицательный контроль."""
import argparse
import json
import re
from collections import Counter, defaultdict
from collections.abc import Callable
from copy import deepcopy
from datetime import date, timedelta
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

from contrast import outcome, runner
from public_source import SNAPSHOTS


def patches(session: dict, plan: dict):
    from junkie.rules import parse_query

    filters = plan.get("filters", {})
    old = filters.get("uploaded_at")
    query = session["query"]
    explicit = re.search(r"\d{4}|год|лет\b|прошл|следующ|предыдущ|вчера|сегодня|завтра|year|ago|last|next", query, re.IGNORECASE)
    if (old and old.get("gte") and old.get("lt") and not session["context"] and not explicit
            and len(re.findall(r"\d+", query)) == 1
            and date.fromisoformat(old["lt"]) - date.fromisoformat(old["gte"]) == timedelta(days=1)):
        parsed = parse_query(query, session["now"], session["timezone"])
        day = parsed["filters"].get("uploaded_at")
        if day and old != day and all(old.get(k) and old[k][4:] == v[4:] for k, v in day.items()):
            yield "year", {"filters": dict(filters, uploaded_at=day)}
    if plan.get("verify_item"):
        kind = "filename" if filters.get("filename") else filters.get("doc_type")
        yield kind if kind in {"filename", "application_form"} else "control", {"verify_item": False}


def trace(row):
    return [{k: v for k, v in step.items() if k not in {"span_id", "duration_ms"}}
            for kind in ("model_steps", "calls") for step in row["trace"][kind]]


def predict(record: dict, run: Callable):
    row = record["row"]
    steps = row["trace"]["model_steps"]
    repeated = run(record, steps)
    if repeated["status"] != "ok" or outcome(repeated) != outcome(row) or trace(repeated) != trace(row):
        raise ValueError("Не воспроизведён запуск " + row["trace_id"])
    plan = steps[0]["output"]
    tests = {}
    for rule, patch in patches(record["session"], plan):
        changed = deepcopy(steps)
        changed[0]["output"].update(patch)
        try:
            result = run(record, changed)
        except ValueError as error:
            if str(error) not in {"Unexpected model call", "Model input or prompt changed"}:
                raise
            tests[rule] = None
        else:
            if result["status"] != "ok":
                raise ValueError("Ошибка сервиса при замене " + rule)
            tests[rule] = outcome(result)
    return {"trace_id": row["trace_id"], "observed": outcome(row),
            "open_first": plan.get("open_first", False), "tests": tests}


def predict_all(root, trial, target):
    records = list(map(json.loads, (trial / "records.jsonl").read_text().splitlines()))
    run = runner(root, records)
    predictions = [predict(record, run) for record in records]
    with target.open("x", encoding="utf-8") as output:
        for item in predictions:
            print(json.dumps(item, sort_keys=True), file=output)


def metrics(value, gold):
    action = value["action"] == gold["action"]
    hit = bool(set(value["result_doc_ids"][:5]) & set(gold["relevant_doc_ids"]))
    return action, hit if gold["action"] == "search" else None


def effect(item, after, gold, before):
    if after is None:
        return "blocked"
    if after == item["observed"]:
        return "unchanged"
    delta = int(0 not in metrics(after, gold)) - int(0 not in before)
    return {1: "helped", -1: "harmed", 0: "neutral"}[delta]


def series_key(trial):
    raw = (trial / "key.json").read_bytes()
    if sha256(raw).hexdigest() != "e6eea8fa0980476519f97b4f4042f717de110cffa39fe969d133ac9cd78079e1":
        raise ValueError("Изменилась привязка запусков к вопросам Junkie")
    return json.loads(raw)


def score(root: Path, trial: Path, target: Path, cases: Path):
    key = series_key(trial)
    gold = {r["id"]: r["expected"] for r in map(json.loads, cases.read_text().splitlines())}
    with ZipFile(root / SNAPSHOTS[0]) as archive:
        rows = json.loads(archive.read("observations.json"))
    original = {r["id"]: (r["metrics"]["ActionAccuracy"]["value"], r["metrics"]["HitRate@5"]["value"])
                for r in rows if r["arm"] == "Junkie" and r["split"] == "dev" and "HitRate@5" in r["metrics"]}
    items = list(map(json.loads, target.read_text().splitlines()))
    if len(items) != len(key) or {r["trace_id"] for r in items} != key.keys() or key.keys() != original.keys():
        raise ValueError("Состав запусков изменился")
    groups = defaultdict(list)
    for item in items:
        tid = item["trace_id"]
        question = key[tid][1]
        before = metrics(item["observed"], gold[question])
        if before != original[tid]:
            raise ValueError("Расхождение с исходной оценкой " + tid)
        for rule, after in item["tests"].items():
            result = effect(item, after, gold[question], before)
            groups[rule, str(item["open_first"])].append((question, result))
            if rule in {"filename", "application_form"}:
                groups["verify_item", "all"].append((question, result))
    print("Совпали исходные оценки", len(items), "из них ошибок", sum(0 in v for v in original.values()))
    print("rule open_first attempts questions changed changed_questions helped harmed blocked")
    for group, entries in sorted(groups.items()):
        counts = Counter(result for _, result in entries)
        changed = [q for q, result in entries if result not in {"blocked", "unchanged"}]
        print(*group, len(entries), len({q for q, _ in entries}), len(changed), len(set(changed)),
              counts["helped"], counts["harmed"], counts["blocked"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "trial", "predictions"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--score", type=Path, metavar="DEV_JSONL")
    args = parser.parse_args()
    if args.score:
        score(args.root, args.trial, args.predictions, args.score)
    else:
        predict_all(args.root, args.trial, args.predictions)
