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


def search_result(report):
    """Вывод только для проверенной замены одной поисковой строки."""
    facts = report.get("facts", {})
    pair = facts.get("comparison", [])
    if not report.get("root_step") or not facts.get("replay_matched") or len(pair) != 2:
        return
    before, after = pair
    doc = after.get("focus")
    if not doc or doc in before["values"] or doc not in after["values"]:
        return
    if facts.get("change", {}).get("fields") != {"query": after["input"]}:
        return
    rank = after["values"].index(doc) + 1
    name = facts.get("candidate_file") or doc
    terms = facts.get("matched_terms", {})
    if checks := facts.get("search_checks"):
        terms = {key: list(checks[key]["matches"]) for key in ("before", "after")}
    reason = "В индексе файла не нашлось совпадений с исходным запросом." if terms.get("before") == [] and terms.get("after") else ""
    return {"file": name, "rank": rank, "reason": reason, "title": "После уточнения запроса файл появился в выдаче"}


def review_lines(review):
    if review.get("error"):
        yield "Не удалось получить предложение модели. Результаты локальных проверок сохранены."
        return
    if review.get("basis") != "local":
        yield plain(review["explanation"])
    if review["limitation"]:
        yield plain(review["limitation"])
    if code := review.get("code"):
        ref = inline(f"{code['file']}:{code['line']}")
        yield f"Предлагаемое место правки в {ref}"
        yield block(code["text"].strip())
    yield "## Что изменить"
    yield plain(review["suggestion"])
    yield "## Как проверить правку"
    yield plain(review["acceptance"])


def rank_table(checks):
    before, after = checks["before"], checks["after"]
    table = ["| Место | Исходная выдача | Повторный поиск |", "| --- | --- | --- |"]
    for i in range(max(len(before["ids"]), len(after["ids"]))):
        row = []
        for side in (before, after):
            if i >= len(side["ids"]):
                row.append("")
                continue
            doc = side["ids"][i]
            name = inline(checks["filenames"][doc])
            row.append(f"**{name}**" if doc == checks["candidate"] else name)
        table.append(f"| {i + 1} | {row[0]} | {row[1]} |")
    return "\n".join(table)


def search_advice(report):
    """Что проверить по результатам повтора, если нет предложения модели."""
    facts = report["facts"]
    checks = facts["search_checks"]
    doc = checks["candidate"]
    return {
        "suggestion": "Проверить расширение запроса в планировщике до первого вызова поиска. "
                      "Сохранить исходные слова и фильтры. Не добавлять термины при поиске по точному имени.",
        "acceptance": "Запустить агента после правки с исходным вопросом без подстановки готовой строки. "
                      f"Сверить содержимое {doc} с жалобой и проверить, есть ли он в первой выдаче. "
                      f"Отдельно запросить файл по имени «{checks['filenames'][doc]}». "
                      "Убедиться, что агент сохранил имя целиком.",
    }


def search_report(report, result):
    facts = report["facts"]
    checks = facts["search_checks"]
    review = report.get("handoff")
    before, after = checks["before"], checks["after"]
    args = checks["arguments"]
    candidate = inline(checks["candidate"])
    step = report["root_step"]
    lines = [f"# {plain(report['project'])}. Файл не попал в первую выдачу",
             f"**Запрос пользователя** {inline(facts['user_query'])}"]
    if report["complaint"]:
        lines.append(f"**Жалоба** {plain(report['complaint'])}")
    lines += [f"**Гипотеза по шагу {step}** {inline(report['failure_type'])}. "
              f"После замены поисковой строки файл {inline(result['file'])} ({candidate}) занял "
              f"{result['rank']}-е место. Код агента остался прежним."]
    if not before["matches"] and after["matches"]:
        words = ", ".join(map(inline, after["matches"]))
        reason = facts.get("cause", {}).get("explanation", "В индексе файла нет совпадений с исходным запросом.")
        lines.append(f"{plain(reason)} После изменения запроса совпали основы {words}.")
    if excerpt := facts.get("excerpt"):
        kind, _, n = excerpt["locator"].partition(":")
        name = {"paragraph": "Абзац", "page": "Страница", "line": "Строка", "slide": "Слайд"}.get(kind, kind)
        quote = re.sub(r"_{5,}", " […] ", excerpt["quote"])
        quote = " ".join(quote.split())
        lines += [f"**{name} {n} в файле** {candidate}", block(quote)]
    if before["ids"]:
        lines.append("Поиск вернул другие документы. Повтор только при пустой выдаче здесь не сработает.")
    if review:
        lines.extend(review_lines(review))
    if not review or review.get("error"):
        advice = search_advice(report)
        lines += ["## Вариант правки", plain(advice["suggestion"]),
                  "## Как проверить правку", plain(advice["acceptance"])]
    lines += ["## Как воспроизвести поиск",
              f"Трейс {inline(report['trace_id'])}. Версия агента {inline(report['git_sha'])}. "
              f"Корпус {inline(facts['corpus_commit'])}."]
    if snippet := facts.get("reproduction"):
        lines += [f"Окружение {inline(facts['fixture_id'])}. Запустите из корня репозитория диагноста "
                  "после подготовки архива. Первый вызов повторяет исходный поиск, во втором меняется "
                  "только поле `query`. Для этих двух вызовов модель не нужна.", block(snippet)]
    else:
        lines += [f"Повторить вызов {inline(report['steps'][step - 1]['name'])} с исходными аргументами.",
                  block(json.dumps(args, ensure_ascii=False, indent=2)),
                  f"Повторить поиск, заменив только поле `query` на {inline(facts['change']['fields']['query'])}."]
    lines += ["Исходная выдача совпала с записью.", rank_table(checks),
              f"Документов после фильтрации {checks['after_filters']}. "
              f"Число файлов хотя бы с одним совпадением изменилось с {before['positive']} до {after['positive']}."]
    if checks.get("code"):
        lines.append("## Где это в коде")
        lines.append("\n".join(f"* {inline(file)}. {plain(note)}" for file, note in checks["code"].items()))
    if checks["without"]:
        lines.append("## Влияние отдельных слов")
        lines.append(f"Каждый раз из расширенного запроса убирали одно слово и смотрели, где окажется {candidate}.")
        table = ["| Убрали | Место файла |", "| --- | --- |"]
        for row in checks["without"]:
            rank = row["rank"] or "Вне первой выдачи"
            table.append(f"| {inline(row['word'])} | {rank} |")
        lines.append("\n".join(table))
    lines.append("## По шагам трейса")
    steps = report["steps"]
    table = ["| Шаг | Что установили | Поле |", "| --- | --- | --- |"]
    for s in steps:
        outcome = s.get("outcome", "Записан в трейсе")
        if s["number"] == step:
            outcome = f"В исходной выдаче нет {candidate}"
        table.append(f"| {s['number']}. {inline(s['name'])} | {outcome} | {inline(s['path'])} |")
    lines.append("\n".join(table))
    lines.append("При повторе использовали записанное решение модели агента. "
                 "Смена запроса повлияла на выдачу. Независимой проверки причины по эталону здесь нет.")
    if report.get("trace_url"):
        lines.append(f"[Открыть трейс в Langfuse](<{report['trace_url']}>)")
    if model := facts.get("agent_model"):
        lines.append(f"Модель агента {inline(model)}.")
    if review and review.get("usage") and not review.get("error"):
        lines.append(f"Вариант правки предложила модель {inline(review['model'])}.")
    calls = facts.get("planner", {}).get("calls", [])
    if any(c["source"] == "recorded" for c in calls):
        lines.append("Для части плана использовали сохранённые ответы модели.")
    return "\n\n".join(lines) + "\n"


def markdown(report, profile):
    result = search_result(report)
    if result and report["facts"].get("search_checks"):
        return search_report(report, result)
    lines = [f"# {plain(profile.name)}. Разбор {inline(report['trace_id'])}"]
    if report.get("trace_url"):
        lines.append(f"[Открыть трейс в Langfuse](<{report['trace_url']}>)")
    extra = report.get("details", "").strip()
    if result:
        extra = ""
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
    if result:
        facts = report["facts"]
        before, after = facts["comparison"]
        lines += [
            f"**{result['title']}.** Файл {inline(result['file'])} занял {result['rank']}-е место.",
            f"Гипотеза по шагу {step}. {result['reason'] or plain(category or report['failure_type'])}",
            "На копии архива воспроизвели исходную выдачу и повторили поиск, изменив только запрос.",
            f"Исходный запрос {inline(before['input'])}. Файла в выдаче не было.",
            f"Проверенный запрос {inline(after['input'])}.",
        ]
    elif step:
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
    if review := report.get("handoff"):
        lines += ["## Для разработчика", *review_lines(review)]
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
        series = "series" in report
        labels = {"fail": "fail" if series else "Влияние подтверждено",
                  "ok": "ok" if series else "Правило выполнено",
                  "unchecked": "Нет отдельной проверки" if series else "Виден в трейсе",
                  "suspect": "Гипотеза", "observed": "Расхождение"}
        table = ["| Шаг | Вызов | Проверка | Поле трейса |", "| --- | --- | --- | --- |"]
        for s in report["steps"]:
            link = inline(s["path"]) if s["path"] else "Шаг отсутствует"
            if s.get("observation_id"):
                link += " " + inline(s["observation_id"])
            table.append(f"| {s['number']} | {inline(s['name'])} | {s.get('outcome') or labels[s['verdict']]} | {link} |")
        lines.append("\n".join(table))
    if report["git_sha"] and (report["files"] or report.get("contract") or result):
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
    checks = list(dict.fromkeys(plain(f["next"]) for f in report["findings"]
                                if not result and f["next"] and f["next"] not in extra))
    if checks and (report.get("replay") or {}).get("edit"):
        lines += ["## Предложение для проверки", *checks]
        checks = []
    if trial := report.get("replay"):
        lines.extend(["## Локальный повтор", *replay_lines(trial)])
    if trial := report.get("verification"):
        lines.extend(["## Проверка изменения", *verification_lines(trial)])
    if extra:
        lines += ["## Подробности проверки", re.sub(r"^(#+) ", r"#\1 ", extra, flags=re.MULTILINE)]
    planner = report.get("facts", {}).get("planner", {})
    if result and planner.get("query_only"):
        lines.append("Цель поиска взяли из записи, где модель видела только вопрос пользователя.")
    for call in planner.get("calls", []):
        source = "новый вызов" if call["source"] == "live" else "сохранённый ответ"
        lines.append(f"{inline(call['name'])}, {inline(call['model'])}, {source}.")
    missing = [plain(note) for note in report["missing"] if note not in extra]
    if missing:
        lines += ["## Чего не хватило", *missing]
    if checks:
        lines += ["## Что проверить", *checks]
    return "\n\n".join(lines) + "\n"
