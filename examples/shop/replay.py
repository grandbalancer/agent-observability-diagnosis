"""Локальный повтор инструментов магазина из шестого семинара."""

import argparse
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from types import ModuleType

COMMIT = "b3448fee526eb235b318284f26941875ed52b9fa"
ENV_SHA256 = "35264a7a12dcc72397b93cb0fe6c89682ab07aa710506ba67b75410cd2075cc0"


def source(repo: Path, name: str) -> bytes:
    path = f"{COMMIT}:06week_evaluation/shop/{name}"
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(repo), "show", path], timeout=10)


def environment(repo: Path) -> ModuleType:
    code = source(repo, "shop_env.py")
    if sha256(code).hexdigest() != ENV_SHA256:
        raise ValueError("Не совпал SHA-256 среды магазина")
    shop = ModuleType("shop_env")
    shop.__file__ = "shop_env.py"
    exec(compile(code, shop.__file__, "exec"), vars(shop))
    return shop


def visible(repo: Path):
    tasks = map(json.loads, source(repo, "tasks.jsonl").splitlines())
    public = {t["task_id"]: t for t in tasks if t["split"] == "visible"}
    for trace in map(json.loads, source(repo, "traces.jsonl").splitlines()):
        if trace["task_id"] in public:
            yield public[trace["task_id"]], trace


def replay(shop: ModuleType, task: dict, steps: list[dict], checks=False) -> dict:
    for step in steps:
        tool, arg = step["tool"], step["arg"]
        if tool not in shop.TOOLS or type(arg) is not (str if tool == "finish" else int):
            raise ValueError("Неизвестный инструмент или неверный тип аргумента")
    config = {"step_budget": task["step_budget"], "faults": task.get("faults", [])}
    state, log = shop.replay(config, steps)
    result = {
        "steps": [{"name": step["tool"], "input": step["arg"], "output": event["obs"], "error": event["error"]}
                  for step, event in zip(steps, log)],
        "final": state["final"],
        "state": {"returns": state["returns"], "cancelled": [
            key for key, order in state["orders"].items() if order["status"] == "отменён"]},
    }
    if checks:
        result["checks"] = {
            "Состояние заказов": shop.check_state(task, state),
            "Агент закончил работу": state["finished"],
            "Обязательные слова в ответе": shop.check_mentions(task, state),
        }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--checks", action="store_true")
    args = parser.parse_args()
    data = json.load(sys.stdin)
    if data["git_sha"] != COMMIT:
        parser.error("Версия магазина отличается от версии трейса")
    task = next((t for t, r in visible(args.repo) if r["trace_id"] == data["trace_id"]), None)
    if task is None:
        parser.error("Трейс отсутствует в открытой части семинара")
    steps = [{"tool": s["name"], "arg": s["input"]} for s in data["steps"]]
    print(json.dumps(replay(environment(args.repo), task, steps, args.checks), ensure_ascii=False))


if __name__ == "__main__":
    main()
