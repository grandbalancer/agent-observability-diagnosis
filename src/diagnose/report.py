"""Отчёт по шагам вызова с проверяемыми ссылками на исходные данные."""

import json
import re
from html import escape

REVIEW_FINAL = "**Состояние изменилось, а ответ остался прежним.** Проверьте, соответствует ли он новым данным."


def plain(value):
    text = escape(" ".join(str(value).splitlines()), quote=False)
    return re.sub(r"([\\`*_\[\]|#])", r"\\\1", text)


def inline(value):
    text = " ".join(str(value).splitlines()).replace("|", r"\|")
    fence = "`" * (1 + max((len(s) for s in re.findall(r"`+", text)), default=0))
    return f"{fence} {text} {fence}" if "`" in text else f"`{text}`"


def block(value):
    return "\n".join("    " + line for line in str(value).split("\n"))


def show(value):
    return inline(json.dumps(value, ensure_ascii=False))


def evidence_lines(item):
    evidence = item["evidence"]
    if item.get("observation_id"):
        yield f"ID наблюдения {inline(item['observation_id'])}."
    facts = [evidence["source"], evidence] if "source" in evidence else [evidence]
    for fact in facts + evidence.get("related", []):
        path = inline(fact["path"])
        if "step" in fact:
            path = f"Шаг {fact['step']}. Значение из объяснения в {path}"
            if fact.get("pointer"):
                path += " внутри JSON по пути " + inline(fact["pointer"])
        if "full_chars" in fact:
            end = fact["offset"] + len(fact["quote"])
            path += f", символы {fact['offset'] + 1}…{end} из {fact['full_chars']}"
        yield path + "\n\n" + block(fact["quote"])
    if evidence.get("field") == "name":
        yield "Цитата подтверждает только выбор инструмента."
    if code := evidence.get("code"):
        ref = inline(f"{code['file']}#{code['line']}")
        yield f"Место для проверки в коде {ref}\n\n" + block(code["text"])


def replay_lines(trial):
    if trial["baseline"] == "matched":
        yield "Все вызовы, их результаты и финальный ответ совпали с трейсом."
    if trial["baseline"] == "mismatch":
        yield "Исходный запуск дал другой результат. Проверку изменения остановили."
    if trial["edit"]:
        action = {"insert_before": "Добавили вызов перед шагом", "replace": "Заменили вызов на шаге",
                  "repeat": "Повторили шаг", "drop": "Удалили шаг"}[trial["edit"]]
        yield f"{action} {trial['step']}."
        if trial["observed"]:
            yield block(json.dumps(trial["observed"], ensure_ascii=False))
        if "before_state" in trial:
            yield f"До {show(trial['before_state'])}\n\nПосле {show(trial['after_state'])}"
        change = "изменился" if trial["final_changed"] else "остался прежним"
        note = "" if "checks_after" in trial else " Достижение цели требует отдельной проверки."
        yield (f"Ошибок до изменения {trial['errors_before']}, после {trial['errors_after']}. "
               f"Финальный ответ {change}.{note}")
    if "checks_before" in trial:
        lines = ["| Проверка | До | После |", "| --- | --- | --- |"]
        labels = {True: "Пройдена", False: "Не пройдена", None: "Нет повтора"}
        for name, passed in trial["checks_before"].items():
            after = trial.get("checks_after", {}).get(name)
            lines.append(f"| {plain(name)} | {labels[passed]} | {labels[after]} |")
        yield "\n".join(lines)
        if all(trial["checks_before"].values()):
            yield "Исходный запуск прошёл все перечисленные проверки. Они не воспроизвели проблему."
    if trial.get("review_final"):
        yield REVIEW_FINAL
    if trial.get("problem"):
        yield plain(trial["problem"])


def verification_lines(trial):
    if trial.get("problem"):
        yield plain(trial["problem"])
        return
    expected = show(trial["expected"])
    yield f"Проверяли поле {inline(trial['outcome'])}. Ожидали {expected}."
    yield f"Исходный запуск совпал с трейсом в {trial['reproduced']} из {trial['runs']} повторов."
    yield (f"До замены аргумента условие нарушено в {trial['before_failed']} из {trial['runs']} повторов, "
           f"после замены в {trial['after_failed']} из {trial['runs']}.")
    yield f"В последней паре запусков получили {show(trial['before'])} до замены и {show(trial['after'])} после."
    for name, errors in trial.get("check_failures", {}).items():
        yield f"{plain(name)}. Провалов до замены {errors['before']}, после {errors['after']}."
    if trial.get("review_final"):
        yield REVIEW_FINAL
    if not trial["confirmed"]:
        yield "Этих результатов недостаточно, чтобы подтвердить влияние шага."


def markdown(report, profile):
    lines = [f"# {plain(profile.name)}. Разбор {inline(report['trace_id'])}"]
    if report.get("trace_url"):
        lines.append(f"[Открыть трейс в Langfuse](<{report['trace_url']}>)")
    extra = report.get("details", "").strip()
    if extra.startswith("# "):
        extra = extra.partition("\n")[2].strip()
    if report["complaint"] and report["complaint"] not in extra:
        lines.append(plain(report["complaint"]))
    if report.get("model_decision", {}).get("failed_check"):
        lines.append("При запуске разбора указали, что агент не прошёл проверку результата.")
    if report.get("source_trace_id", report["trace_id"]) != report["trace_id"]:
        lines.append(f"ID запуска в локальном архиве {inline(report['source_trace_id'])}.")
    if report.get("model_version"):
        usage = report["usage"]
        lines.append(f"Модель {inline(report['model_version'])}. На входе {usage['input_tokens']} токенов, "
                     f"на выходе {usage['output_tokens']}.")
    step = report["root_step"]
    category = profile.taxonomy.get(report["failure_type"])
    if step:
        title = f"Повтор подтвердил влияние шага {step}" if report["status"] == "confirmed" else f"Гипотеза по шагу {step}"
        first = next((item for item in report["findings"] if item["step"] == step and item["status"] == "confirmed"), None)
        conclusion = first["reason"] if first else category
        lines.append(f"**{title}.** {plain(conclusion or 'Тип сбоя требует уточнения').rstrip('.')}.")
        if category and category != conclusion:
            lines.append(f"Вид сбоя по таксономии проекта {inline(report['failure_type'])}. {plain(category)}.")
    elif report["failure_type"] == "none":
        lines.append("**Сбой не найден.** Проверенный результат совпал с эталоном.")
    else:
        lines.append("**Причина не установлена.**")
    if "series" in report:
        lines.append(f"Статус {inline(report['status'])}. Запусков агента при проверке {report['replay_count']}.")
        for other in report["secondary"]:
            cause = profile.taxonomy[other["failure_type"]]
            cause = next((f["reason"] for f in report["findings"] if f["name"] == other["step"]), cause)
            mark = "Вторая причина" if other["necessity"] == "needed" and report["status"] == "confirmed" else "Также проверяли"
            lines.append(f"{mark} {inline(other['step'])}. {plain(cause)}.")
        if report["series"]:
            table = ["| Что меняли | Не прошли проверку |", "| --- | --- |"]
            for run in report["series"]:
                count = f"{run['wrong']} из {run['total']}" if run['total'] else "Серия не завершена"
                table.append(f"| {plain(run['change'])} | {count} |")
            lines.append("\n".join(table))
            if report.get("consistency_note"):
                lines.append(plain(report["consistency_note"]))
    if report.get("steps"):
        if report.get("order_note"):
            lines.append(plain(report["order_note"]))
        labels = {"fail": "Влияние подтверждено", "suspect": "Гипотеза", "observed": "Расхождение",
                  "unchecked": "Нет проверки", "ok": "Правило выполнено"}
        if "series" in report:
            labels.update(ok="ok", fail="fail", unchecked="не проверено")
        table = ["| Шаг | Вызов | Проверка | Поле трейса |", "| --- | --- | --- | --- |"]
        for s in report["steps"]:
            link = inline(s["path"]) if s["path"] else "Шаг отсутствует"
            if s.get("observation_id"):
                link += " " + inline(s["observation_id"])
            table.append(f"| {s['number']} | {inline(s['name'])} | {labels[s['verdict']]} | {link} |")
        lines.append("\n".join(table))
    if report["git_sha"] and (report["files"] or report.get("contract")):
        lines.append(f"Версия кода {inline(report['git_sha'])}.")
    previous_step = None
    for item in sorted(report["findings"], key=lambda row: row["step"]):
        if item["step"] != previous_step:
            lines.append(f"## Шаг {item['step']}. {inline(item['name'])}")
            previous_step = item["step"]
        if item["reason"] != category and item["reason"] not in extra:
            lines.append(plain(item["reason"]))
        if item.get("evidence"):
            lines.extend(evidence_lines(item))
    if report["observation"]:
        lines.append(plain(report["observation"]))
    if report["next"]:
        lines.append(plain(report["next"]))
    checks = list(dict.fromkeys(plain(f["next"]) for f in report["findings"] if f["next"] and f["next"] not in extra))
    if checks and (report.get("replay") or {}).get("edit"):
        lines += ["## Предложение для проверки", *checks]
        checks = []
    if trial := report.get("replay"):
        lines.extend(["## Локальный повтор", *replay_lines(trial)])
    if trial := report.get("verification"):
        lines.extend(["## Проверка изменения", *verification_lines(trial)])
    if extra:
        lines += ["## Подробности проверки", re.sub(r"^(#+) ", r"#\1 ", extra, flags=re.MULTILINE)]
    missing = [plain(note) for note in report["missing"] if note not in extra]
    if missing:
        lines += ["## Чего не хватило", *missing]
    if checks:
        lines += ["## Что проверить", *checks]
    return "\n\n".join(lines) + "\n"
