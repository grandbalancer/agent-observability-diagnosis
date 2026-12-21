"""Дашборд прогона из Langfuse или журнала разборов со сверкой по summary.json."""
import argparse
import json
import os
from collections import Counter, defaultdict
from datetime import datetime
from math import isclose
from pathlib import Path
from statistics import mean
from urllib.parse import urlsplit

import httpx
from dotenv import load_dotenv

from benchmarks.harness.adapters.junkie_schema import TYPES
from benchmarks.harness.common import ROOT, jsonl, sha256
from benchmarks.harness.suite import case_file, run_id
from benchmarks.harness.score import consensus, percentile
from benchmarks.analysis.restore_path import records


TRACES = "/api/public/traces"
EXAMPLES = ("S01", "S24", "S30", "S36", "S39")


def read_traces(client: httpx.Client, name: str) -> list[dict]:
    rows = []
    page = 1
    while True:
        params = {"name": name, "page": page, "limit": 100, "orderBy": "id.asc"}
        result = client.get(TRACES, params=params).raise_for_status().json()
        for trace in result["data"]:
            row = trace["metadata"] or {}
            if trace["name"] != name or trace["id"] != row.get("analysis_id"):
                raise ValueError(f"Неверное имя или analysis_id у трейса {trace['id']}")
            row["start_ms"] = datetime.fromisoformat(trace["timestamp"].replace("Z", "+00:00")).timestamp() * 1000
            row["diagnosis"] = trace["output"]
            rows.append(row)
        if page >= result["meta"]["totalPages"]:
            break
        page += 1
    if not rows:
        raise ValueError(f"В проекте нет трейсов {name}")
    keys = {(r["mode"], r["case_id"], r["repeat"]) for r in rows}
    if len(keys) != len(rows) or len(rows) != result["meta"]["totalItems"]:
        raise ValueError("Повторяются разборы или изменилось число трейсов. Проверьте имя и завершение загрузки.")
    if len({r["execution"] for r in rows}) != 1:
        raise ValueError("В одном прогоне смешаны живые разборы и локальный реплей.")
    return rows


def from_log(record) -> dict:
    timestamp = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
    return dict(record["metadata"], diagnosis=record["output"], start_ms=timestamp.timestamp() * 1000)


def read_log(path: Path, name: str) -> tuple[list[dict], dict[str, dict]]:
    logs = {r["analysis_id"]: r for r in records(path) if r["name"] == name}
    if not logs:
        raise ValueError(f"В журнале нет разборов {name}")
    rows = [from_log(r) for r in logs.values()]
    if len({(r["mode"], r["case_id"], r["repeat"]) for r in rows}) != len(rows):
        raise ValueError("Повторяются разборы в журнале")
    return rows, logs


def m10(rows) -> dict[str, float]:
    elapsed = [r["duration_ms"] for r in rows]
    costs = [r["cost_usd"] for r in rows]
    return {
        "n": len(rows), "p50_ms": percentile(elapsed, .50), "p95_ms": percentile(elapsed, .95),
        "total_ms": sum(elapsed), "total_cost_usd": sum(costs), "mean_cost_usd": mean(costs),
        "max_replays": max(r["replay_count"] for r in rows), "max_steps": max(r["steps"] for r in rows),
    }


def check_summary(groups, summary) -> None:
    if set(groups) != set(summary["dev"]):
        raise ValueError("Набор режимов в Langfuse отличается от summary.json")
    for mode, rows in groups.items():
        dev = summary["dev"][mode]
        batches = [("все", rows, dev["consensus"])]
        for i, metrics in enumerate(dev["repeats"], 1):
            batches.append((i, [r for r in rows if r["repeat"] == i], metrics))
        for label, batch, metrics in batches:
            expected = metrics["M10"]
            if len(batch) != expected["n"]:
                raise ValueError(f"{mode}, повтор {label}. Получено {len(batch)} из {expected['n']} разборов")
            for key, value in m10(batch).items():
                if not isclose(value, expected[key], abs_tol=1e-9):
                    raise ValueError(f"{mode}, повтор {label}, {key}. Langfuse {value}, сводка {expected[key]}")


def share(count, total) -> str:
    return f"{count}/{total} ({count / total:.1%})" if total else "нет вызовов"


def indicators(rows) -> dict[str, str | int]:
    stats = m10(rows)
    intake = [r["intake_ms"] for r in rows]
    cases = defaultdict(list)
    for row in rows:
        cases[row["case_id"]].append(row)
    waits = [max(r["start_ms"] + r["duration_ms"] for r in group) - min(r["start_ms"] for r in group)
             for group in cases.values()]
    steps = [r["steps"] for r in rows]
    replays = [r["replay_count"] for r in rows]
    statuses = Counter(r["status"] for r in rows)
    if set(statuses) - {"confirmed", "probable", "unresolved"}:
        raise ValueError("В Langfuse встретился неизвестный статус разбора")
    escalated = statuses["probable"] + statuses["unresolved"]
    by_case = sum(consensus([r["diagnosis"] for r in group])["status"] != "confirmed"
                  for group in cases.values())
    errors = sum(r["tool_errors"] for r in rows)
    stopped = sum("budget" in r["termination"] for r in rows)
    return {
        "Разборов": len(rows),
        "Приём заявки, P50 / P95, мс": f"{percentile(intake, .50):.4f} / {percentile(intake, .95):.4f}",
        "Полный разбор, P50 / P95, мс": f"{stats['p50_ms']:.3f} / {stats['p95_ms']:.3f}",
        "Стоимость разбора, средняя / максимум, USD":
            f"{stats['mean_cost_usd']:.6f} / {max(r['cost_usd'] for r in rows):.6f}",
        "До конца всех повторов кейса, P50 / P95, мс":
            f"{percentile(waits, .50):.1f} / {percentile(waits, .95):.1f}",
        "Стоимость всех повторов кейса, средняя, USD": f"{stats['total_cost_usd'] / len(cases):.6f}",
        "Попыток вызова модели": sum(r["model_calls"] for r in rows),
        "По расходу токенов, USD": f"{sum(r['usage_usd'] for r in rows):.6f}",
        "Резерв при ошибках, USD": f"{sum(r['reserved_usd'] for r in rows):.6f}",
        "Суммарная стоимость, USD": f"{stats['total_cost_usd']:.6f}",
        "Подтверждено (`confirmed`)": share(statuses["confirmed"], len(rows)),
        "Предварительный вывод (`probable`)": share(statuses["probable"], len(rows)),
        "Отказ от диагноза (`unresolved`)": share(statuses["unresolved"], len(rows)),
        "Эскалации инженеру по запускам": share(escalated, len(rows)),
        "Эскалации инженеру по консенсусу": share(by_case, len(cases)),
        "Остановки по бюджету": share(stopped, len(rows)),
        "Отказы диагноста (`service_error`)": share(sum(r["termination"] == "service_error" for r in rows), len(rows)),
        "Ошибки вызовов инструментов": share(errors, sum(steps)),
        "Шагов на разбор, среднее / P95 / максимум":
            f"{mean(steps):.2f} / {percentile(steps, .95)} / {max(steps)}",
        "Запусков агента на разбор, среднее / P95 / максимум":
            f"{mean(replays):.2f} / {percentile(replays, .95)} / {max(replays)}",
        "Всего запусков агента": sum(replays),
    }


def replay_series(runs, root) -> tuple[list, list, list]:
    # Порядок спанов в API может меняться. Для сравнения берём самую полную подстановку.
    series = defaultdict(list)
    omitted = []
    for run in runs:
        if run["phase"] == "confirmation":
            series[tuple(run["substitutions"])].append(run)
        elif run["phase"] == "necessity" and run["omitted"] == root:
            omitted.append(run)
    control = series.pop((), [])
    last = max(series, key=len, default=())
    return control, series[last], omitted


def predict(rules, runs, rule) -> tuple[str | None, str, str]:
    """Восстанавливаем диагноз на выбранных кейсах по наблюдениям и сериям подстановок."""
    if not rules["findings"]:
        missing = ", ".join(rules["missing"])
        reason = "Недостающие поля " + missing if missing else "Нет нарушений и полного эталона"
        return None, "unresolved", reason
    finding = rules["findings"][0]
    root = finding["step"]
    evidence = ", ".join(finding["reasons"])
    if not rule:
        return root, "probable", evidence
    n = rule["n"]
    control, repaired, omitted = replay_series(runs, root)
    if not control or not repaired:
        return root, "probable", evidence + ". Нет двух серий повторов"
    last = repaired[0]["substitutions"]
    before = sum(root in r["failed_steps"] and not r["correct"] for r in control)
    after = sum(not r["correct"] for r in repaired)
    evidence += f". Ошибки до {before}/{len(control)}, после {after}/{len(repaired)}"
    confirmed = all((len(control) == len(repaired) == n, root in last,
                     before >= rule["high"], after <= rule["low"]))
    if len(last) > 1:
        if not omitted:
            return root, "probable", evidence + ". Не проверена необходимость исправления корня"
        wrong = sum(not r["correct"] for r in omitted)
        evidence += f", без исправления корня {wrong}/{len(omitted)}"
        confirmed = confirmed and len(omitted) == n and wrong >= rule["high"]
    return root, "confirmed" if confirmed else "probable", evidence


def forecast_clean(out, basis):
    """Принятый эталон может проверять только часть запроса."""
    if "complete_reference" not in out and "check_result" not in out:
        # В первых прогонах проверку итога не записывали. Сохраняем исходный прогноз.
        return None, "none", "probable", f"Принят эталон {basis}. В журнале нет проверки итога"
    if not out.get("complete_reference", {}).get("complete"):
        return None, None, "unresolved", f"Эталон {basis} проверяет только часть условий"
    if not out.get("check_result", {}).get("correct"):
        return None, None, "unresolved", f"Совпадение с эталоном {basis} не подтверждено"
    return None, "none", "probable", f"Итог совпал с полным эталоном {basis}"


def forecast(spans, rule) -> tuple[str | None, str | None, str, str]:
    """Восстанавливаем шаг, вид и статус по спанам до отчёта."""
    out = {s["name"]: s["output"] for s in spans if s["name"] != "report" and s["output"] is not None}
    rules = out["rules"]
    runs = [s["output"] for s in spans if s["name"] == "replay" and s["output"] and "correct" in s["output"]]
    reference = next((out[name] for name in ("check_reference", "rules_reference")
                      if out.get(name, {}).get("basis")), None)
    if not rules["findings"] and reference and not rules["missing"]:
        checked = out.get("rules_with_reference", rules)
        basis = {"model": "модели", "rules": "из правил"}.get(reference["basis"], reference["basis"])
        if not checked["findings"]:
            return forecast_clean(out, basis)
        root, status, evidence = predict(checked, runs, rule)
        status = "probable" if reference["basis"] == "model" else status
        return root, TYPES.get(root), status, f"{evidence}. Эталон {basis}"
    root, status, evidence = predict(rules, runs, rule)
    return root, TYPES.get(root), status, evidence


def check_all(rows, observations) -> str:
    """Сверяем прогноз с отчётом для каждого запуска сервиса, включая повторы."""
    mismatches = []
    checked = skipped = 0
    for row in rows:
        if row["mode"] != "service":
            continue
        spans, actual = observations(row)
        if not any(s["name"] == "rules" and s["output"] is not None for s in spans):
            skipped += 1
            continue
        predicted = forecast(spans, row["rule"])[:3]
        if predicted != (actual["root_step"], actual["failure_type"], actual["status"]):
            mismatches.append(row["case_id"])
        checked += 1
    if not checked:
        return "Нет запусков сервиса с выходом правил."
    text = f"Прогноз совпал с отчётом в {checked - len(mismatches)} из {checked} запусков сервиса."
    if skipped:
        text = f"В {checked} из {checked + skipped} запусков есть выход правил. " + text
    if mismatches:
        text += " Расхождения в " + ", ".join(sorted(set(mismatches))) + "."
    return text


def self_check(rows, expected, observations, link, examples=EXAMPLES) -> list[str]:
    cases = {r["case_id"]: r for r in rows if r["mode"] == "service" and r["repeat"] == 1}
    lines = ["## Проверка по шагам", "",
             check_all(rows, observations), "",
             "В таблице показываем первый запуск сервиса. Восстанавливаем решение по выходам правил, эталону и повторам агента. "
             "Если в журнале есть результат сверки с эталоном, учитываем его. Шаг, вид сбоя и статус сверяем с отчётом после прогноза. "
             "Отдельно сравниваем шаг и вид сбоя из отчёта с разметкой набора.", "",
             "| Кейс | Наблюдение | Прогноз | Отчёт | Проверка по разметке |",
             "|---|---|---|---|---|"]
    matches = checked = correct_count = crashes = 0
    for case_id in examples:
        if case_id not in cases:
            continue
        row = cases[case_id]
        spans, actual = observations(row)
        rules = next((s["output"] for s in spans if s["name"] == "rules"), None)
        if rules is None and row["termination"] == "service_error":
            gold = expected[case_id]
            crash = next((s["output"] for s in spans if s["name"] == "diagnosis_error"), None)
            where = f" ({crash['exception']} в `{crash['where']}`)" if crash else ""
            lines.append(f"| {case_id} | Разбор прервался ошибкой диагноста{where} | — | отказ сервиса, unresolved | "
                         f"расхождение ({gold['root_step']}, {gold['failure_type']}) |")
            checked += 1
            crashes += 1
            continue
        if rules is None:
            raise ValueError(f"{case_id}. В трейсе нет выхода шага rules")
        root, kind, status, evidence = forecast(spans, row["rule"])
        gold = expected[case_id]
        matches += (root, kind, status) == (actual["root_step"], actual["failure_type"], actual["status"])
        checked += 1
        url = link(row)
        predicted = f"{root or 'нет шага'}, {kind or 'нет вида'}, {status}"
        report = f"{actual['root_step'] or 'нет шага'}, {actual['failure_type'] or 'нет вида'}, {actual['status']}"
        correct = (actual["root_step"], actual["failure_type"]) == (gold["root_step"], gold["failure_type"])
        correct_count += correct
        name = f"[{case_id}]({url})" if url else case_id
        lines.append(f"| {name} | {evidence} | {predicted} | {report} | "
                     f"{'верно' if correct else 'расхождение'} ({gold['root_step']}, {gold['failure_type']}) |")
    if not checked:
        return lines[:4] + ["В прогоне нет выбранных примеров."]
    predictions = checked - crashes
    outcome = f"Совпадений с отчётом {matches}/{predictions}" if predictions else "Прогнозов нет"
    if crashes:
        outcome += f". Отказов до прогноза {crashes}"
    lines.extend(["", f"{outcome}. С разметкой совпало {correct_count}/{checked}. "
                  f"Проверено {checked} из {len(examples)} выбранных трейсов."])
    return lines


def validate(rows, summary):
    groups = defaultdict(list)
    for row in rows:
        groups[row["mode"]].append(row)
    if any(row["code_sha256"] != summary["code_sha256"] for row in rows):
        raise ValueError("Версия кода в Langfuse расходится со сводкой")
    check_summary(groups, summary)
    cases = case_file(summary)
    if sha256(cases.read_bytes()) != summary["service_dev_sha256"]:
        raise ValueError("Версия разметки отличается от сводки")
    expected = {case["id"]: case["expected"] for case in jsonl(cases)}
    if any(row["case_id"] not in expected for row in rows):
        raise ValueError("Среди трейсов встретился кейс вне набора прогона")
    return groups, expected


def dashboard(client, name, summary, log=None, examples=EXAMPLES) -> str:
    if log is not None:
        rows, logs = read_log(log, name)

        def observations(row):
            record = logs[row["analysis_id"]]
            return record["spans"], record["output"]

        def link(row):
            return None
    else:
        rows = read_traces(client, name)
        fetched = {}

        def observations(row):
            key = row["analysis_id"]
            if key not in fetched:
                fetched[key] = client.get(f"{TRACES}/{key}").raise_for_status().json()
            trace = fetched[key]
            return trace["observations"], trace["output"]

        def link(row):
            return client.base_url.join(fetched[row["analysis_id"]]["htmlPath"])
    groups, expected = validate(rows, summary)
    model = summary["diagnosis_model"]
    if rows[0]["execution"] == "replay":
        execution = "локальный реплей"
        ttft = ("Модель отключена, ответы читаются из журнала. Стоимость модели взята "
                "из исходного запуска, время относится к локальному воспроизведению.")
    elif rows[0]["execution"] == "live":
        execution = f"живой запуск с {model}" if model else "живой запуск без модели"
        ttft = "Клиент получает ответ целиком, без потока токенов." if model else "Модель отключена."
    else:
        raise ValueError("Неизвестный тип запуска")
    modes = list(summary["dev"])
    suite = "Holdout" if summary.get("service_eval_split") == "holdout" else "Dev"
    where = "в Langfuse" if log is None else "по журналу разборов"
    lines = [f"# {suite} {where}, {name}", "",
             f"Источник `{name}`, {execution}. Один трейс соответствует одному разбору. "
             "Сценарии исключены. Время приёма измеряем до выдачи `analysis_id`, полное время до готовности данных отчёта. Загрузку в Langfuse выполняем после замера.", "",
             "| Показатель | " + " | ".join(modes) + " |",
             "|---|" + "---:|" * len(modes)]
    columns = [indicators(groups[mode]) for mode in modes]
    for label in columns[0]:
        lines.append(f"| {label} | " + " | ".join(str(c[label]) for c in columns) + " |")
    lines += ["", f"Время до первого токена (TTFT), P50 и P95 неприменимы. {ttft}", "",
              "Инженеру передаём предварительные выводы и разборы без диагноза. Отказы диагноста уже входят в число разборов без диагноза. "
              "По консенсусу считаем одно решение на кейс. Если ни один вывод не набрал большинства, кейс тоже уходит инженеру.", "",
              "Статусы и остановки считаем от числа разборов. Знаменатель для ошибок инструментов "
              "включает все вызовы `Runtime.call`, в том числе обращения к модели. "
              "Повторы агента включают неудачные попытки. Стоимость рассчитана по ставкам конфигурации. В итог входит резерв за вызовы без данных о расходе.", "",
              "Время всех повторов считаем от старта первого до конца последнего. Все поля M10 совпали с `summary.json` "
              "по режимам и каждому повтору.", ""]
    lines += self_check(rows, expected, observations, link, examples)
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", help="Имя прогона, например sol, rules, replay или holdout-rules")
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--out", type=Path, help="Записать Markdown в файл")
    parser.add_argument("--examples", nargs="+", default=list(EXAMPLES),
                        help="Кейсы для проверки прогноза по шагам")
    parser.add_argument("--log", type=Path, help="Журнал разборов (.jsonl или .jsonl.gz) вместо Langfuse")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    name = run_id(args.run)
    try:
        summary = json.loads(args.summary.read_text(encoding="utf-8"))
        if args.log:
            report = dashboard(None, name, summary, log=args.log, examples=args.examples)
        else:
            host = os.environ["LANGFUSE_HOST"]
            if urlsplit(host).hostname not in {"127.0.0.1", "localhost", "::1"}:
                raise ValueError("Для дашборда нужен локальный адрес Langfuse")
            auth = (os.environ["LANGFUSE_PUBLIC_KEY"], os.environ["LANGFUSE_SECRET_KEY"])
            with httpx.Client(base_url=host, auth=auth, timeout=30, trust_env=False) as client:
                report = dashboard(client, name, summary, examples=args.examples)
        if args.out:
            args.out.write_text(report, encoding="utf-8")
        else:
            print(report, end="")
    except (KeyError, ValueError, OSError, httpx.HTTPError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
