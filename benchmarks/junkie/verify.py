"""Найти первое расхождение с исполнением кода в папке записанных запусков."""

import argparse
from pathlib import Path

from benchmarks.harness.common import json_bytes, sha256
from benchmarks.harness.evidence import resolve
from .engine import Divergence, Engine
from .traces import read


def verify(trace, engine):
    if not trace["complete"]:
        return {"status": "unavailable", "reason": "Трейс неполный"}
    try:
        engine.run(trace)
    except Divergence as diff:
        saved = resolve(trace, diff.path)
        if saved != diff.saved:
            raise ValueError(f"Не удалось проверить ссылку {diff.path}") from diff
        return {"status": "different", "step": diff.step, "path": diff.path,
                "recorded": sha256(json_bytes(saved)), "replayed": sha256(json_bytes(diff.repeated))}
    except ValueError as exc:
        return {"status": "unavailable", "reason": str(exc)}
    return {"status": "matched"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("code", "corpus", "traces", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    parser.add_argument("--ignore-digests", action="store_true", help="Сравнение при прежнем составе полей")
    args = parser.parse_args()
    engine = Engine(args.code, args.corpus)
    rows = {}
    for source in sorted(args.traces.glob("*.json")):
        trace = read(source)
        if args.ignore_digests:
            for step in trace["model_steps"]:
                step.pop("response_sha256", None)
                step.pop("output_sha256", None)
        key = trace["trace_id"]
        if key in rows:
            parser.error(f"Повторный ID {key}")
        rows[key] = dict(trace_id=key, **verify(trace, engine))
    if not rows:
        parser.error("Нет записей для проверки")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(b"".join(json_bytes(r) + b"\n" for r in rows.values()))


if __name__ == "__main__":
    main()
