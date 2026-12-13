"""Повторы Junkie на четырёх наборах. Эталонные ответы читает только оценщик."""

import argparse
import sys
from pathlib import Path

from kt3.common import json_bytes, sha256
from kt3.evidence import resolve

from . import rank
from .engine import Engine
from .plan import DATA, cached, get_plan
from .search import inputs, variants
from .traces import load, read


def datasets(archives):
    yield "full-02", load(archives)
    for name in ("new", "injected", "control"):
        yield name, [read(p) for p in sorted((DATA / name / "traces").glob("*.json"))]


def predict(traces, engine, plans, scores, folder):
    from .investigate import investigate
    from .summary import markdown

    folder.mkdir(parents=True, exist_ok=True)
    rows = []
    for trace in traces:
        case = trace["trace_id"].rsplit("/", 1)[-1]
        plan = get_plan(trace, plans)
        report = investigate(trace, engine, plan, scores)
        if not report["before"] or report["missing"]:
            raise ValueError(f"Неполный повтор {case}, {report['missing']}")
        for pointer, digest in report["references"].items():
            if sha256(json_bytes(resolve(trace, pointer))) != digest:
                raise ValueError(f"Не совпала ссылка {pointer}")
        rows.append(json_bytes({"id": case, "report": report}) + b"\n")
        if case in {"E16", "E20", "E45", "E84", "E99", "E116", "E122", "E123", "E127"}:
            (folder / f"{case}.md").write_text(markdown(trace, report), encoding="utf-8")
    data = b"".join(rows)
    (folder / "predictions.jsonl").write_bytes(data)
    print(folder.name, len(rows), sha256(data), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archives", "code", "corpus", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--bge", type=Path)
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--ranks", type=Path, default=rank.RANKS)
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    plans = cached()
    batches = list(datasets(args.archives))
    if args.bge:
        pairs = {}
        for _, traces in batches:
            for trace in traces:
                engine.run(trace)
                pairs.update(inputs(variants(trace, engine, get_plan(trace, plans))))
        print(len(pairs), "пар", flush=True)
        scores = rank.local(pairs, args.bge, args.python)
        with args.out.open("wb") as file:
            for key in sorted(pairs):
                file.write(json_bytes(dict(key=key, logit=scores[key], revision=rank.REVISION)) + b"\n")
        return
    scores = rank.recorded(args.ranks)
    for name, traces in batches:
        predict(traces, engine, plans, scores, args.out / name)


if __name__ == "__main__":
    main()
