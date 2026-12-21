"""Метрики повторов и цена последовательного голосования."""
from statistics import mean, pstdev


def spread(values):
    if not values:
        return None
    return {"mean": mean(values), "min": min(values), "max": max(values),
            "range": max(values) - min(values), "std": pstdev(values)}


def resources(groups):
    # Одна группа — повторы одного кейса. В харнессе они выполняются последовательно.
    result = {}
    for field in ("duration_ms", "cost_usd"):
        series = [[r[field] for r in group] for group in groups]
        result[field] = {"single": spread([v for group in series for v in group]),
                         "consensus": spread([sum(group) for group in series])}
    return result


def comparison(repeats, consensus, groups):
    single = {}
    for metric, result in consensus.items():
        if not isinstance(result, dict) or "value" not in result:
            continue
        values = [r[metric]["value"] for r in repeats if r[metric]["value"] is not None]
        single[metric] = spread(values)
    return {"single_run": single, "resources_per_case": resources(groups)}


def number(value, precision=4):
    return "—" if value is None else f"{value:.{precision}f}"


def case_table(reports, voted):
    lines = ["", "## Один запуск и консенсус", "",
             "| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |",
             "|---|---|---:|---:|"]
    def row(label, report, ms, usd):
        diagnosis = " / ".join(str(report[k] or "—") for k in ("failure_type", "root_step", "status"))
        return f"| {label} | {diagnosis} | {ms:.2f} | {usd:.6f} |"
    for i, report in enumerate(reports, 1):
        lines.append(row(i, report, report["duration_ms"], report["cost_usd"]))
    costs = resources([reports])
    lines.append(row("Консенсус", voted, costs["duration_ms"]["consensus"]["mean"],
                     costs["cost_usd"]["consensus"]["mean"]))
    for key, unit in (("duration_ms", "мс"), ("cost_usd", "USD")):
        stat = costs[key]["single"]
        lines.append(f"\nОдин запуск, {unit}: среднее {stat['mean']:.6f}, "
                     f"min–max {stat['min']:.6f}–{stat['max']:.6f}, σ {stat['std']:.6f}.")
    return "\n".join(lines) + "\n"


def dev_report(by_mode):
    lines = ["# Результаты на dev", "",
             "Доли рассчитаны на собственном знаменателе каждой метрики. σ — стандартное отклонение "
             "по запускам (делитель N). Для M8 нужны несколько запусков. Прочерк означает, что знаменатель равен нулю."]
    for mode, results in by_mode.items():
        lines += ["", f"## {mode}", "",
                  "| Метрика | Один запуск, среднее | Min | Max | σ | Консенсус |",
                  "|---|---:|---:|---:|---:|---:|"]
        for name, stat in results["single_run"].items():
            v = results["consensus"][name]
            cells = [number(stat[k]) if stat else "—" for k in ("mean", "min", "max", "std")]
            cells.append(f"{v['sum']}/{v['n']}" if v["n"] else "—")
            lines.append("| " + " | ".join([name, *cells]) + " |")
        lines += ["", "Затраты на один кейс. Для консенсуса суммируются последовательные разборы.", "",
                  "| Режим | Единица | Среднее | Min | Max | σ |", "|---|---|---:|---:|---:|---:|"]
        for field, unit in (("duration_ms", "мс"), ("cost_usd", "USD")):
            for kind, label in (("single", "Один запуск"), ("consensus", "Консенсус")):
                stat = results["resources_per_case"][field][kind]
                cells = [number(stat[k], 6) if stat else "—" for k in ("mean", "min", "max", "std")]
                lines.append("| " + " | ".join([label, unit, *cells]) + " |")
    return "\n".join(lines) + "\n"
