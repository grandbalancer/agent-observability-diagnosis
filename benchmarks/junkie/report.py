"""Короткий отчёт для инженера. Снимки и ссылки остаются в локальном JSON."""

import json
from html import escape

EFFECTS = {
    "returned": "В конечный ответ вернулся документ, подходящий по проверяемым условиям.",
    "unchanged": "Действие, порядок документов и признак продолжения выдачи остались прежними.",
    "changed": "Ответ изменился. Для оценки нового ответа нужен независимый критерий.",
    "untested": "Влияние изменения на ответ пока не проверено.",
}
LOCATION = {
    "present": "Файл есть в конечном ответе.",
    "not_searched": "Агент не вызывал поиск.",
    "after_search": "Поиск вернул файл. В итоговый ответ он не попал.",
    "filtered": "Файл не прошёл фильтры последнего запроса.",
    "filename_fallback": "Поиск по похожему имени пропустил файл.",
    "no_overlap": "Файл прошёл фильтры. После обработки текста у запроса и файла нет общих токенов.",
    "below_limit": "Файл прошёл фильтры и получил положительную оценку, но оказался ниже первой страницы.",
}
REASONS = {
    "filename": "Имя в фильтре отличается от имени файла в запросе.",
    "selection": "Проверили, что вернёт агент при выборе одного из уже найденных файлов.",
    "duplicate": "В запросе остались только условия из фильтров, но модель добавила текст для поиска.",
    "explicit": "Фильтр на выходе разбора расходится с явным условием запроса.",
    "extra_filter": "Дополнительный фильтр исключает явно указанный файл.",
    "year": "Год не задан явно. Для сравнения взят год обращения.",
    "model": "Вариант для сравнения предложила модель.",
}
NEXT = {
    "filename": "Проверить, как агент переносит полное имя из запроса в фильтр.",
    "selection": "Проверить, достаточно ли названия и имени файла для выбора. Сравнить с выбором по фрагментам найденных документов.",
    "duplicate": "Проверить, как разбор запроса отделяет свойства файла от поисковых слов.",
    "explicit": "Проверить границы фильтра на документе, который попадает ровно на границу.",
    "extra_filter": "Проверить, почему агент добавил ограничение к поиску по имени.",
    "year": "Согласовать правило выбора года, если пользователь назвал только день и месяц.",
}


def inline(value):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return "`" + escape(" ".join(text.split()).replace("`", "'"), quote=False) + "`"


def result(row):
    ids = ", ".join(row["result_doc_ids"]) or "пусто"
    more = {True: "да", False: "нет", None: "не записано"}[row.get("has_more")]
    return f"{inline(row['action'])} | {inline(ids)} | {more}"


def markdown(trace, report, show_names=True):
    complaint = report["complaint"]
    step = report["root_step"]
    lines = ["# Разбор запроса", "", inline(trace["session"]["query"]), ""]
    if complaint:
        lines.extend(["Жалоба " + inline(complaint), ""])
    lines += ["Трейс " + inline(trace["trace_id"]), "",
              "Вероятный шаг " + inline(step) if step else "Причина не установлена.", "",
              report["observation"], ""]
    rule = report["rule"]
    if rule:
        lines.extend([REASONS[rule], ""])
    target = report["target"]
    if target and target["basis"] == "history":
        lines += [f"Слово {inline(target['term'])} есть в одном файле из списка, {inline(target['ids'][0])}. "
                  "Этот файл уже был в прошлой выдаче. В названиях кандидатов слова нет. "
                  "Совпадение по слову даёт гипотезу о нужном файле.", ""]
    elif target and target["ids"]:
        label = "Файл из жалобы " if target["basis"] == "complaint" else "Файлы по запросу "
        lines += [label + inline(target["ids"]) + ".", ""]
    if report["location"]:
        lines += [LOCATION[report["location"]], ""]
    if report["change"]:
        lines.extend(["Подстановка " + inline(report["change"]), "", EFFECTS[report["effect"]], ""])
    lines += ["| Запуск | Действие | Документы | Есть продолжение |", "| --- | --- | --- | --- |",
              "| Запись | " + result(trace["final"]) + " |"]
    for key, name in [("before", "Повтор"), ("after", "С заменой")]:
        if report[key]:
            lines.append(f"| {name} | {result(report[key])} |")
    lines += ["", "## Что проверили", ""]
    plan = trace["spans"].get("parse_query", {}).get("output")
    if plan:
        lines += ["Выход `parse_query` " + inline(plan), ""]
    for i, call in enumerate(trace["calls"]):
        args = inline(call["arguments"])
        lines += [f"Вызов {i+1} {inline(call['name'])} {args}. Статус {inline(call['status'])}.", ""]
    choice = trace["spans"].get("choose")
    if choice:
        for pos, item in enumerate(choice.get("input", {}).get("candidates", []), 1):
            name = " " + inline(item["filename"]) if show_names and item.get("filename") else ""
            lines.append(f"{pos}. {inline(item['doc_id'])}{name}")
        lines += ["", "Выход `choose` " + inline(choice.get("output")), ""]
        if trace["session"]["context"] and "context" not in choice.get("input", {}):
            lines += ["В запросе есть история диалога. В `choose` она не передана.", ""]
    for key, name in [("before", "Исходный поиск"), ("after", "Поиск с заменой")]:
        for i, item in enumerate((report[key] or {}).get("attempts", []), 1):
            lines += [f"{name}, попытка {i}. После фильтров осталось {item['after_filters']}. "
                      f"Поиск вернул {inline(item['ids'])}.", ""]
    for label, ok, path in report["checks"]:
        lines += [f"{label}. {'Совпало' if ok else 'Расхождение'} в {inline(path)}.", ""]
    if report["verdicts"].get("choose") == "unverified":
        lines.extend(["Правильность выбора файла не установлена.", ""])
    for message in report["missing"]:
        if message == "Изменился вход choose":
            message += ". Старое решение модели к новому запросу неприменимо"
        lines.extend([message + ".", ""])
    suggestion = report["proposal"]
    if suggestion and suggestion["step"] != "unknown":
        lines += ["## Гипотеза Sol", "", inline(suggestion["step"]) + " " + inline(suggestion["reason"]), "",
                  "Как опровергнуть " + inline(suggestion["refutes"]), ""]
    if complaint and report.get("model_saw_complaint") is False:
        lines += ["Гипотеза записана до получения жалобы.", ""]
    next_step = NEXT.get(rule)
    if choice and not next_step:
        next_step = "Сравнить переданные названия с запросом. Проверить выбор с тем же списком и доступным контекстом."
    if not next_step and report["status"] == "unresolved":
        if not report["before"]:
            next_step = "Сверить код и снимок архива, повторить исходный запрос."
        elif not target:
            next_step = "Сверить выдачу с ожидаемым действием и нужным файлом из жалобы."
    if next_step:
        lines.extend(["## Следующая проверка", "", next_step, ""])
    return "\n".join(lines).rstrip() + "\n"
