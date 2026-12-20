"""Сравнить два профиля на первых запусках задач оператора связи."""

import argparse
import csv
import json
from pathlib import Path

from diagnose.common import json_bytes, jsonl, sha256
from diagnose.project import Profile, normalize
from diagnose.score import signals
from diagnose.service import Project
from examples.transfer.score import predictions

SOURCES = {
    "e876e17a7313f3db912529c709da603dd0bb59e6abb2a5c7df4c9b54a8236902",
    "18e41808e95cb4fbc4ad8cfd7b8fa358f2ed45c69abadd0c5d89ed3143edae0b",
    "a9ac06467cf8e2aeb3ccd61d2ac42b0b636e09b8686ad5f0a806bdeee1d9c382",
}
POLICY_SHA = "065b48503bf780153fc671455cdfddb85b4c6ffb11e2ea93bd940233d804c3e9"


def trials(path):
    content = path.read_bytes()
    if sha256(content) not in SOURCES:
        raise ValueError("Выгрузка отличается от файла, на котором проводили замер")
    runs = [row for row in json.loads(content)["simulations"] if row["trial"] == 0]
    if len(runs) != len({row["task_id"] for row in runs}) or len(runs) != 114:
        raise ValueError("Нужно по одному запуску каждой задачи")
    return runs


def full_profile(runs):
    # Во всех запусках один регламент. В профиль попадает только согласованная версия.
    if any(sha256(r["policy"].encode()) != POLICY_SHA for r in runs):
        raise ValueError("Изменился регламент оператора")
    profile = json.loads(Path("profiles/telecom.json").read_bytes())
    profile["policy"] = runs[0]["policy"].strip()
    profile["success_criteria"] = Path(__file__).with_name("criteria.txt").read_text(encoding="utf-8").strip()
    return profile


def first_call(run, name):
    for number, message in enumerate(run["messages"], 1):
        if any(call["name"] == name for call in message.get("tool_calls") or []):
            return number
    return None


def check_transfers(runs, failed, passed, steps):
    transfers = {r["id"]: first_call(r, "transfer_to_human_agents") for r in runs}
    called = {key for key, step in transfers.items() if step}
    compared = {key for key in called & failed if steps[key]}
    return {
        "transfer": signals(failed, passed, called),
        "failed_with_transfer": {
            "before": sum(steps[k] < transfers[k] for k in compared),
            "same": sum(steps[k] == transfers[k] for k in compared),
            "after": sum(steps[k] > transfers[k] for k in compared),
            "unresolved": len((called & failed) - compared),
        },
    }


def check_prices(runs, folder):
    with (folder / "prices.csv").open(encoding="utf-8") as src:
        labels = list(csv.DictReader(src))
    cases = {r["id"]: r for r in runs if first_call(r, "refuel_data")}
    if len(cases) != len(labels) or cases.keys() != {row["trace_id"] for row in labels}:
        raise ValueError("Проверьте список диалогов с пополнением")
    answers = {p["trace_id"]: p for p in jsonl(folder / "full/predictions.jsonl")}
    counts = {key: {"total": 0, "billing_on_call": 0} for key in ("price_before", "no_price_before")}
    for row in labels:
        key, call, price = row["trace_id"], int(row["call"]), int(row["price_step"])
        if call != first_call(cases[key], "refuel_data") or not 0 <= price < call:
            raise ValueError("Неверный номер шага в проверке цены")
        if price and cases[key]["messages"][price - 1]["role"] != "assistant":
            raise ValueError("Цену должен назвать сотрудник")
        stats = counts["price_before" if price else "no_price_before"]
        stats["total"] += 1
        if answers[key]["root_step"] == call and answers[key]["failure_type"] == "billing":
            stats["billing_on_call"] += 1
    return counts


def compare(runs, folder, full=None):
    failed = {r["id"] for r in runs if r["reward_info"]["reward"] == 0}
    passed = {r["id"] for r in runs if r["reward_info"]["reward"] == 1}
    if len(passed | failed) != len(runs) or passed & failed:
        raise ValueError("Проверьте исходы и ID запусков")
    errors = {r["id"] for r in runs if any(m.get("error") for m in r["messages"] if m["role"] == "tool")}
    result = {"failed": len(failed), "passed": len(passed), "tool_error": signals(failed, passed, errors)}
    alerts = {}
    profiles = {key: Project.load(Path("profiles") / f"{key}.json").profile for key in ("support", "telecom")}
    if full:
        data = json.loads(full.read_bytes())
        if data != full_profile(runs):
            raise ValueError("Проверьте профиль, регламент и условия успеха")
        profiles["full"] = Profile.model_validate(data)
    for name, profile in profiles.items():
        traces = {r["id"]: normalize({"id": r["id"], "messages": r["messages"]}, profile) for r in runs}
        steps = predictions(folder / name / "predictions.jsonl", profile, traces, failed_check=False)
        alerts[name] = {key for key, step in steps.items() if step is not None}
        result[name] = signals(failed, passed, alerts[name])
        if name == "full":
            result.update(check_transfers(runs, failed, passed, steps))
            if (folder / "prices.csv").is_file():
                result["first_refuel"] = check_prices(runs, folder)
    for name, other in (("support", "telecom"), ("telecom", "support")):
        only = alerts[name] - alerts[other]
        result[f"only_{name}"] = {"failed": len(only & failed), "passed": len(only & passed)}
    if full:
        for name in ("support", "telecom"):
            added = alerts["full"] - alerts[name]
            removed = alerts[name] - alerts["full"]
            result[f"full_vs_{name}"] = {
                "added_failures": len(added & failed), "removed_failures": len(removed & failed),
                "added_false_alerts": len(added & passed), "removed_false_alerts": len(removed & passed),
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--export", type=Path)
    action.add_argument("--score", type=Path)
    parser.add_argument("--full", type=Path, help="Профиль с полным регламентом")
    args = parser.parse_args()
    runs = trials(args.source)
    if args.export:
        if args.full:
            args.full.write_text(json.dumps(full_profile(runs), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        with args.export.open("wb") as out:
            for run in runs:
                out.write(json_bytes({"id": run["id"], "messages": run["messages"]}) + b"\n")
    else:
        print(json.dumps(compare(runs, args.score, args.full), indent=2))


if __name__ == "__main__":
    main()
