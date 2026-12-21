"""Оценка решения об эскалации: когда сервис отдаёт разбор инженеру, а когда закрывает сам.

Решение сервиса — статус консенсуса трёх запусков: `confirmed` закрывается без проверки,
`probable` и `unresolved` уходят инженеру. По разметке набора считаем, были ли эти решения верными.

    python -m benchmarks.analysis.escalation
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from benchmarks.harness.common import ROOT, jsonl
from benchmarks.harness.score import consensus

RUNS = {
    "dev": (ROOT / "benchmarks/harness/results/sol", ROOT / "benchmarks/datasets/service_eval/dev.jsonl"),
    "holdout": (ROOT / "benchmarks/harness/results/holdout-sol", ROOT / "benchmarks/datasets/service_eval/holdout/holdout-1.4.jsonl"),
}

REASONS = {
    "wrong": "Диагноз неверен: эскалация защитила от ошибки",
    "model_reference": "Верно, но эталон предложила модель: по контракту не выше probable",
    "none_by_contract": "Верно «сбоя нет»: по контракту всегда probable",
    "not_reproduced": "Верно, но повтор не подтвердил: сбой не проявился в итоге или подстановка не исправила",
    "insufficient_data": "Без диагноза: в трейсе нет нужных полей",
    "no_rule": "Без диагноза: данные есть, правил и эталона не хватило",
    "service_error": "Без диагноза: отказ диагноста",
}


def classify(report, gold):
    correct = (report["failure_type"], report["root_step"]) == (gold["failure_type"], gold["root_step"])
    if report["status"] == "confirmed":
        return "confirmed_correct" if correct else "confirmed_wrong"
    if report["status"] == "unresolved":
        if report["termination"] in ("insufficient_data", "service_error"):
            return report["termination"]
        return "no_rule"
    if not correct:
        return "wrong"
    if report["failure_type"] == "none":
        return "none_by_contract"
    if any(p.get("error") == "model_reference_not_confirmable" or p.get("reason") == "model_reference_not_confirmable"
           for p in report.get("problems", [])) or (report.get("reference") or {}).get("basis") == "model":
        return "model_reference"
    return "not_reproduced"


def evaluate(run: Path, cases: Path) -> dict:
    gold = {case["id"]: case["expected"] for case in jsonl(cases)}
    groups = defaultdict(list)
    for row in jsonl(run / "predictions.jsonl"):
        if row["mode"] == "service" and row["id"] in gold:
            groups[row["id"]].append(row)
    labels = {cid: classify(consensus(rows), gold[cid]) for cid, rows in sorted(groups.items())}
    single = Counter(classify(row, gold[cid]) for cid, rows in groups.items() for row in rows)
    counts = Counter(labels.values())
    escalated = [cid for cid, label in labels.items() if not label.startswith("confirmed")]
    errors = [cid for cid, label in labels.items()
              if label in {"wrong", "confirmed_wrong", "insufficient_data", "no_rule", "service_error"}]
    return {
        "cases": len(labels),
        "confirmed": counts["confirmed_correct"] + counts["confirmed_wrong"],
        "confirmed_wrong": counts["confirmed_wrong"],
        "confirmed_wrong_single_runs": single["confirmed_wrong"],
        "single_runs_confirmed": single["confirmed_correct"] + single["confirmed_wrong"],
        "escalated": len(escalated),
        "errors": len(errors),
        "errors_escalated": sum(cid in escalated for cid in errors),
        "escalated_correct": sum(counts[k] for k in ("model_reference", "none_by_contract", "not_reproduced")),
        "reasons": {key: [cid for cid, label in labels.items() if label == key] for key in REASONS},
    }


def render(results: dict, fixed=False) -> str:
    title = "Оценка решения об эскалации"
    if fixed:
        title += " после исправлений H15 и H24"
    command = "python -m benchmarks.analysis.escalation" + (" --fixed" if fixed else "")
    lines = ["# " + title, "",
             "Сервис закрывает разбор сам только при `confirmed`. `probable` и `unresolved` уходят инженеру. "
             "Берём консенсус трёх запусков сервиса с GPT 6.2 Sol и сверяем с разметкой. "
             f"Скрипт: `{command}`.", "",
             "| Показатель | Dev | Holdout |", "|---|---:|---:|"]
    d, h = results["dev"], results["holdout"]
    rows = [
        ("Кейсов", d["cases"], h["cases"]),
        ("Закрыто без инженера (`confirmed`)", d["confirmed"], h["confirmed"]),
        ("Из них неверных", f"{d['confirmed_wrong']}/{d['confirmed']}", f"{h['confirmed_wrong']}/{h['confirmed']}"),
        ("То же по отдельным запускам",
         f"{d['confirmed_wrong_single_runs']}/{d['single_runs_confirmed']}",
         f"{h['confirmed_wrong_single_runs']}/{h['single_runs_confirmed']}"),
        ("Отдано инженеру", d["escalated"], h["escalated"]),
        ("Кейсы без верного диагноза, ушедшие инженеру", f"{d['errors_escalated']}/{d['errors']}",
         f"{h['errors_escalated']}/{h['errors']}"),
        ("Отдано инженеру при верном диагнозе", f"{d['escalated_correct']}/{d['escalated']}",
         f"{h['escalated_correct']}/{h['escalated']}"),
    ]
    lines += [f"| {a} | {b} | {c} |" for a, b, c in rows]
    lines += ["", "## Почему разбор ушёл инженеру", "", "| Причина | Dev | Holdout |", "|---|---|---|"]
    for key, text in REASONS.items():
        cell = lambda r: f"{len(r['reasons'][key])}: " + ", ".join(r["reasons"][key]) if r["reasons"][key] else "0"
        lines.append(f"| {text} | {cell(d)} | {cell(h)} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, help="Записать Markdown в файл")
    parser.add_argument("--json", type=Path, help="Записать результат в JSON")
    parser.add_argument("--fixed", action="store_true", help="Взять повторный прогон holdout после исправлений")
    args = parser.parse_args()
    runs = RUNS.copy()
    if args.fixed:
        runs["holdout"] = ROOT / "benchmarks/harness/results/holdout-sol-fixed", RUNS["holdout"][1]
    results = {name: evaluate(*paths) for name, paths in runs.items()}
    text = render(results, args.fixed)
    if args.json:
        args.json.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
