"""Повторы Junkie на четырёх наборах. Эталонные ответы читает только оценщик."""

import argparse
import sys
from pathlib import Path

from benchmarks.harness.common import json_bytes, jsonl, sha256
from benchmarks.harness.evidence import resolve

from . import rank, turion
from .collect import verify_choices
from .engine import Engine
from .plan import DATA, cached, get_plan, jobs
from .search import inputs, variants
from .traces import load, read


def datasets(archives):
    verify_choices(DATA / "control")
    yield "full-02", load(archives)
    for name in ("new", "injected", "control"):
        yield name, [read(p) for p in sorted((DATA / name / "traces").glob("*.json"))]


def predict(traces, engine, plans, scores, folder, judge, check_passages, review_changes=False):
    from .investigate import investigate
    from .summary import markdown

    folder.mkdir(parents=True, exist_ok=True)
    rows = []
    for trace in traces:
        case = trace["trace_id"].rsplit("/", 1)[-1]
        plan = get_plan(trace, plans)
        if len(plan["calls"]) != len(list(jobs(trace))):
            raise ValueError(f"Неполный план запроса {case}")
        pairs = inputs(variants(trace, engine, plan))
        if not pairs.keys() <= scores.keys() or not pairs.keys() <= judge.keys():
            raise ValueError(f"Не хватает оценок BGE или Turion для {case}")
        report = investigate(trace, engine, plan, scores, judge=judge, check_passages=check_passages,
                             review_changes=review_changes)
        if not report["before"] or report["missing"]:
            raise ValueError(f"Неполный повтор {case}, {report['missing']}")
        for pointer, digest in report["references"].items():
            if sha256(json_bytes(resolve(trace, pointer))) != digest:
                raise ValueError(f"Не совпала ссылка {pointer}")
        rows.append(json_bytes({"id": case, "report": report}) + b"\n")
        if report["findings"] or trace["final"]["action"] == "no_result":
            (folder / f"{case}.md").write_text(markdown(trace, report), encoding="utf-8")
    data = b"".join(rows)
    (folder / "predictions.jsonl").write_bytes(data)
    print(folder.name, len(rows), sha256(data), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--archives", type=Path)
    source.add_argument("--batch", type=Path, help="Папка с traces, usage.jsonl и plans.jsonl")
    for name in ("code", "corpus", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    model = parser.add_mutually_exclusive_group()
    model.add_argument("--bge", type=Path)
    model.add_argument("--turion", type=Path)
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--ranks", type=Path)
    parser.add_argument("--judgements", type=Path)
    parser.add_argument("--passages", action="store_true", help="Проверить совпадения в тексте документов")
    parser.add_argument("--review", action="store_true", help="Проверить фрагменты и отобрать одну рекомендацию")
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    if args.batch:
        verify_choices(args.batch)
        plans = cached(args.batch / "plans.jsonl")
        records = [read(p) for p in sorted((args.batch / "traces").glob("*.json"))]
        ids = [record["trace_id"].rsplit("/", 1)[-1] for record in records]
        expected = [row["id"] for row in jsonl(args.batch / "requests.jsonl")]
        if not ids or sorted(ids) != sorted(expected) or len(set(ids)) != len(ids):
            parser.error("Состав трейсов отличается от набора запросов")
        if any(len(get_plan(t, plans)["calls"]) != len(list(jobs(t))) for t in records):
            parser.error("В plans.jsonl не хватает записей")
        batches = [(args.batch.name, records)]
    else:
        plans = cached()
        batches = list(datasets(args.archives))
    if args.bge or args.turion:
        reranker = turion if args.turion else rank
        pairs = {}
        for _, traces in batches:
            for trace in traces:
                engine.run(trace)
                pairs.update(inputs(variants(trace, engine, get_plan(trace, plans))))
        print(len(pairs), "пар", flush=True)
        scores = reranker.local(pairs, args.bge or args.turion, args.python)
        with args.out.open("wb") as file:
            for key in sorted(pairs):
                file.write(json_bytes(dict(key=key, logit=scores[key], revision=reranker.REVISION)) + b"\n")
        return
    folder = args.batch or DATA
    scores = rank.recorded(args.ranks or folder / "ranks.jsonl")
    judge = turion.recorded(args.judgements or folder / "turion.jsonl")
    for name, traces in batches:
        predict(traces, engine, plans, scores, args.out / name, judge, args.passages, args.review)


if __name__ == "__main__":
    main()
