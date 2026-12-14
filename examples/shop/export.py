"""Экспорт открытых трейсов магазина после проверки наблюдений."""

import argparse
import json
from pathlib import Path

from replay import COMMIT, environment, replay, visible


def export(repo: Path):
    shop = environment(repo)
    for task, trace in visible(repo):
        inputs = [{"tool": s["tool"], "arg": s["arg"]} for s in trace["steps"]]
        result = replay(shop, task, inputs)
        steps = [{"tool": s["name"], "arg": s["input"], "obs": s["output"], "error": s["error"]}
                 for s in result["steps"]]
        if steps != trace["steps"]:
            raise ValueError(f"Не совпал повтор {trace['trace_id']}")
        yield {"trace_id": trace["trace_id"], "metadata": {"git_sha": COMMIT},
               "query": task["text"], "steps": steps, "final": result["final"]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = list(export(args.repo))
    if len(rows) != 90 or len({r["trace_id"] for r in rows}) != len(rows):
        raise ValueError("Ожидалось 90 разных трейсов")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


if __name__ == "__main__":
    main()
