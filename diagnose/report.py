"""Отчёт для инженера."""

import json


def markdown(report, profile):
    lines = [f"# {profile.name}. Разбор {report['trace_id']}"]
    if report["complaint"]:
        lines.append(report["complaint"])
    step = report["root_step"]
    if step:
        category = profile.taxonomy.get(report["failure_type"], "Тип сбоя требует уточнения")
        lines.append(f"**Вероятная причина на шаге {step}.** {category}.")
    else:
        lines.append("**Причина не установлена.**")
    if report["files"]:
        lines.append(f"Версия кода `{report['git_sha']}`.")
    for finding in report["findings"]:
        evidence = finding["evidence"]
        lines.append(f"Шаг {finding['step']}, `{finding['name']}`. {finding['reason']}")
        for item in [evidence["source"], evidence] if "source" in evidence else [evidence]:
            lines.append(f"`{item['path']}`\n\n> " + item["quote"].replace("\n", "\n> "))
        if evidence.get("field") == "name":
            lines.append("Цитата подтверждает только выбор инструмента.")
        if code := evidence.get("code"):
            lines.append(f"Место для проверки в коде `{code['file']}#{code['line']}`\n\n    {code['text'].strip()}")

    if report["observation"]:
        lines.append(report["observation"])
    if report["next"]:
        lines.append(report["next"])
    if trial := report["replay"]:
        lines.append("## Локальный повтор")
        if trial["baseline"] == "matched":
            lines.append("Все вызовы, их результаты и финальный ответ совпали с трейсом.")
        if trial["baseline"] == "mismatch":
            lines.append("Исходный запуск дал другой результат. Проверку изменения остановили.")
        if trial["edit"]:
            action = {"insert_before": "Добавили вызов перед шагом", "replace": "Заменили вызов на шаге",
                      "repeat": "Повторили шаг", "drop": "Удалили шаг"}[trial["edit"]]
            lines.append(f"{action} {trial['step']}.")
            if trial["observed"]:
                lines.append("    " + json.dumps(trial["observed"], ensure_ascii=False))
            if "before_state" in trial:
                for label, key in (("До", "before_state"), ("После", "after_state")):
                    lines.append(f"{label} `{json.dumps(trial[key], ensure_ascii=False)}`")
            change = "изменился" if trial["final_changed"] else "остался прежним"
            lines.append(f"Ошибок до изменения {trial['errors_before']}, после {trial['errors_after']}. "
                         f"Финальный ответ {change}. Достижение цели требует отдельной проверки.")
        if trial.get("problem"):
            lines.append(trial["problem"])
    lines.extend(report["missing"])
    checks = [f["next"] for f in report["findings"] if f["next"]]
    if checks:
        lines += ["## Что проверить", *checks]
    return "\n\n".join(lines) + "\n"
