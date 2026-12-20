"""Сравнить два профиля на первых запусках задач оператора связи."""

import argparse
import json
from pathlib import Path

from diagnose.common import json_bytes, sha256
from diagnose.project import normalize
from diagnose.score import signals
from diagnose.service import Project
from examples.transfer.score import predictions

SOURCE_SHA = "e876e17a7313f3db912529c709da603dd0bb59e6abb2a5c7df4c9b54a8236902"


def trials(path):
    content = path.read_bytes()
    if sha256(content) != SOURCE_SHA:
        raise ValueError("Выгрузка отличается от файла, на котором проводили замер")
    runs = [row for row in json.loads(content)["simulations"] if row["trial"] == 0]
    if len(runs) != len({row["task_id"] for row in runs}) or len(runs) != 114:
        raise ValueError("Нужно по одному запуску каждой задачи")
    return runs


def compare(runs, folder):
    failed = {r["id"] for r in runs if r["reward_info"]["reward"] == 0}
    passed = {r["id"] for r in runs if r["reward_info"]["reward"] == 1}
    if len(passed | failed) != len(runs) or passed & failed:
        raise ValueError("Проверьте исходы и ID запусков")
    errors = {r["id"] for r in runs if any(m.get("error") for m in r["messages"] if m["role"] == "tool")}
    result = {"failed": len(failed), "passed": len(passed), "tool_error": signals(failed, passed, errors)}
    alerts = {}
    for name in ("support", "telecom"):
        profile = Project.load(Path("profiles") / f"{name}.json").profile
        traces = {r["id"]: normalize({"id": r["id"], "messages": r["messages"]}, profile) for r in runs}
        steps = predictions(folder / name / "predictions.jsonl", profile, traces, failed_check=False)
        alerts[name] = {key for key, step in steps.items() if step is not None}
        result[name] = signals(failed, passed, alerts[name])
    for name, other in (("support", "telecom"), ("telecom", "support")):
        only = alerts[name] - alerts[other]
        result[f"only_{name}"] = {"failed": len(only & failed), "passed": len(only & passed)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--export", type=Path)
    action.add_argument("--score", type=Path)
    args = parser.parse_args()
    runs = trials(args.source)
    if args.export:
        with args.export.open("wb") as out:
            for run in runs:
                out.write(json_bytes({"id": run["id"], "messages": run["messages"]}) + b"\n")
    else:
        print(json.dumps(compare(runs, args.score), indent=2))


if __name__ == "__main__":
    main()
