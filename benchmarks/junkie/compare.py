"""Повторить диагностику на всех открытых запросах base и на новом наборе."""

import argparse
from pathlib import Path

from benchmarks.harness.common import json_bytes, sha256
from benchmarks.harness.evidence import resolve
from benchmarks.analysis.real_junkie import diagnose as original

from .diagnose import diagnose
from .engine import Engine
from .report import markdown
from .suggest import ask, client
from .traces import load, read

DATA = Path(__file__).parent / "data"


def compare(traces, recording, engine, folder):
    model = client(recording)
    rows = []
    for trace in traces:
        case = trace["trace_id"].split("/")[-1]
        proposal, usage = ask(model, trace)
        baseline = original(trace)
        short = diagnose(trace)
        rules = diagnose(trace, engine=engine)
        report = diagnose(trace, engine=engine, proposal=proposal)
        if not report["before"]:
            raise ValueError(f"Не удалось воспроизвести {case}, {report['missing']}")
        for pointer, digest in report["references"].items():
            if sha256(json_bytes(resolve(trace, pointer))) != digest:
                raise ValueError(f"Не совпала ссылка {pointer}")
        row = {"id": case, "original_step": baseline["root_step"], "trace_step": short["root_step"],
               "rules_step": rules["root_step"], "rules_effect": rules["effect"],
               "model_step": proposal.step, "request_sha256": usage["request_sha256"], "report": report}
        rows.append(row)
        if case in {"E16", "E84", "E116", "E118", "E114"}:
            (folder / f"{case}.md").write_text(markdown(trace, report, show_names=False), encoding="utf-8")
    with (folder / "predictions.jsonl").open("wb") as file:
        for row in rows:
            file.write(json_bytes(row) + b"\n")
    print(folder.name, len(rows), "разборов", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archives", "code", "corpus", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    for name in ("new", "injected", "full-02"):
        folder = DATA if name == "full-02" else DATA / name
        recording = folder / "sol.jsonl"
        if name == "full-02":
            traces = load(args.archives)
        else:
            traces = [read(p) for p in sorted((folder / "traces").glob("*.json"))]
        folder = args.out / name
        folder.mkdir(parents=True, exist_ok=True)
        compare(traces, recording, engine, folder)


if __name__ == "__main__":
    main()
