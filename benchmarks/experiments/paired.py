"""Сравнение на одних и тех же запросах Junkie и запусках магазина."""

import csv
from pathlib import Path

from benchmarks.harness.common import jsonl
from benchmarks.junkie.complaints import proposal
from benchmarks.junkie.score import passes

DATA = Path(__file__).resolve().parent


def index(rows, key, size):
    records = {r[key]: r for r in rows}
    if len(records) != size or len(rows) != size:
        raise ValueError(f"Ожидалось {size} разных записей по {key}")
    return records


def junkie() -> None:
    source = DATA.parent / "junkie"
    runs = index(jsonl(source / "measurements/transfer/predictions.jsonl"), "id", 44)
    original, mixed, recommended = {}, {}, {}
    for case, run in runs.items():
        report = run["report"]
        if report["trace_id"].split("/")[-1] != case:
            raise ValueError(f"Чужой трейс в {case}")
        original[case] = report["before"]
        trial = next((t for t in report["trials"] if t["kind"] == "mixed" and t.get("after")), None)
        if trial:
            if set(trial["change"]) != {"query"}:
                raise ValueError(f"В {case} менялся не только запрос")
            mixed[case] = trial["after"]
        change = proposal(report)
        if change:
            if change != trial:
                raise ValueError(f"В {case} рекомендовали другое изменение")
            recommended[case] = change["after"]

    labels = index(jsonl(source / "data/transfer/labels.jsonl"), "id", 44)
    before = {i for i in runs if passes(original[i], labels[i])}
    print(f"Junkie. Исходная выдача прошла проверку в {len(before)} из {len(runs)} случаев")
    for name, changes in (("Все повторы", mixed), ("По рекомендации", recommended)):
        after = {i for i in runs if passes(changes.get(i, original[i]), labels[i])}
        changed = sum(r["result_doc_ids"] != original[i]["result_doc_ids"] for i, r in changes.items())
        print(f"{name}. Выбрали {len(changes)}, изменились списки у {changed}, прошли {len(after)}")
        print("  Исправили", len(after - before), *sorted(after - before))
        print("  Испортили", len(before - after), *sorted(before - after))


def shop_runs() -> tuple[dict, dict]:
    saved = index(jsonl(DATA / "shop/predictions.jsonl"), "trace_id", 90)
    checked = index(jsonl(DATA / "transfer/shop/predictions.jsonl"), "trace_id", 90)
    with (DATA / "shop/cases.csv").open(encoding="utf-8") as file:
        cases = index(list(csv.DictReader(file)), "trace_id", 90)
    for i, run in checked.items():
        old, trial = saved[i], run["replay"]
        same = all(old[k] == run[k] for k in ("trace_sha256", "model_key", "status", "root_step"))
        same_edit = all(old["replay"].get(k) == trial.get(k) for k in ("edit", "step"))
        success = all(trial["checks_before"].values())
        if not same or not same_edit or trial["baseline"] != "matched":
            raise ValueError(f"Разные входы, прогнозы или изменения в {i}")
        if success != (cases[i]["task_success"] == "True"):
            raise ValueError(f"Разный исход заказа в {i}")

    labeled = [i for i in cases if cases[i]["adjudicated"] == "True"]
    keys = {checked[i]["model_key"] for i in labeled}
    if len(keys) != len(labeled) or keys != {r["model_key"] for r in checked.values()}:
        raise ValueError("Нужен один размеченный запуск на каждый вход модели")
    print(f"Магазин. Из {len(checked)} запусков осталось {len(keys)} разных входов")
    return checked, {i: cases[i] for i in labeled if cases[i]["adjudicated_step"]}


def shop() -> None:
    checked, cases = shop_runs()
    for outcome in ("False", "True"):
        group = [i for i in cases if cases[i]["task_success"] == outcome]
        exact = [i for i in group if checked[i]["status"] == "probable"
                 and str(checked[i]["root_step"]) == cases[i]["adjudicated_step"]]
        print(f"  task_success={outcome}. Первый ошибочный шаг совпал в {len(exact)} из {len(group)}")
        for name in ("last_step", "last_tool_error"):
            print(" ", name, sum(cases[i][name] == cases[i]["adjudicated_step"] for i in group))
        if outcome == "False":
            edits = {i: checked[i]["replay"] for i in group if checked[i]["replay"].get("checks_after")}
            fixed = [i for i, t in edits.items() if i in exact and t["step"] == checked[i]["root_step"]
                     and all(t["checks_after"].values())]
            print("  Проверили изменений", len(edits))
            print("  Точный шаг и все проверки прошли", len(fixed), *fixed)
            print("  Состояние изменилось при прежнем ответе", sum(bool(edits[i].get("review_final")) for i in fixed))


if __name__ == "__main__":
    junkie()
    shop()
