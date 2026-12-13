"""Сравнение BGE и Turion на одних и тех же карточках Junkie."""

import argparse
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from kt3.common import json_bytes, jsonl, write_json
from kt4.real_junkie import archive_bytes

from . import rank, search
from .engine import Engine
from .plan import DATA, cached, get_plan
from .score import passes
from .traces import load


def predict(traces, engine):
    plans = cached()
    scores = {"bge": rank.recorded(),
              "turion": {r["key"]: r["logit"] for r in jsonl(DATA / "turion.jsonl")}}
    for trace in traces:
        plan = get_plan(trace, plans)
        if not plan.get("terms") or trace["spans"]["parse_query"]["output"].get("open_first"):
            continue
        case = trace["trace_id"].split("/")[-1]
        variants = search.variants(trace, engine, plan)
        if not variants or variants[0]["ids"] != trace["final"]["result_doc_ids"]:
            raise ValueError(f"Не удалось повторить исходный поиск {case}")
        results = {v["kind"]: v["ids"] for v in variants}
        for model, values in scores.items():
            compared = search.comparison(variants, values)
            if not compared:
                raise ValueError(f"Для {case} не хватает оценок {model}")
            original, mixed = compared
            merged = original.copy()
            for doc, value in mixed.items():
                merged[doc] = max(merged.get(doc, value), value)
            results[f"{model}_merged"] = sorted(merged, key=merged.get, reverse=True)[:5]
            results[f"{model}_original_thr"] = [doc for doc, value in original.items() if value >= 0]
        yield {"id": case, "results": results}


def evaluate(rows, archives):
    with ZipFile(BytesIO(archive_bytes("full-02", archives))) as archive:
        cases = map(json.loads, archive.read("junkie/cases.jsonl").splitlines())
        labels = {r["id"]: r["expected"] for r in cases if r["fixture_id"] == "base"}
    methods = {key: dict(passed=0, improved=0, regressed=0, hit_at_1=0, hit_at_5=0)
               for key in rows[0]["results"]}
    search_n = 0
    for row in rows:
        expected = labels[row["id"]]
        relevant = set(expected["relevant_doc_ids"]) if expected["action"] == "search" else set()
        search_n += bool(relevant)
        passed = {}
        for name, ids in row["results"].items():
            result = {"action": "search" if ids else "no_result", "result_doc_ids": ids}
            passed[name] = passes(result, expected)
            methods[name]["hit_at_1"] += bool(relevant.intersection(ids[:1]))
            methods[name]["hit_at_5"] += bool(relevant.intersection(ids[:5]))
        for name, ok in passed.items():
            methods[name]["passed"] += ok
            methods[name]["improved"] += ok and not passed["original"]
            methods[name]["regressed"] += not ok and passed["original"]
    return {"n": len(rows), "search_n": search_n, "methods": methods}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archives", "code", "corpus", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    args.out.mkdir(parents=True, exist_ok=True)
    predictions = args.out / "predictions.jsonl"
    with predictions.open("wb") as file:
        for row in predict(load(args.archives), engine):
            file.write(json_bytes(row) + b"\n")
    summary = evaluate(jsonl(predictions), args.archives)
    write_json(args.out / "summary.json", summary)
    print(summary)


if __name__ == "__main__":
    main()
