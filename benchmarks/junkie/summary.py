"""Отчёт по одной жалобе. Подробные данные каждого повтора остаются в JSON."""

from html import escape

from .report import LOCATION, inline

LABELS = {
    "without_type": "Без фильтра по типу документа",
    "mixed": "Два языка", "translation": "Перевод", "pdf_repair": "Склейка букв",
    "pdf_repair_translation": "Склейка и перевод", "selection": "Подстановка выбора",
    "year": "Год обращения", "duplicate": "Без дублирования",
    "extra_filter": "Без лишнего фильтра", "explicit": "Условие из запроса",
    "filename": "Имя из запроса", "unsupported_filter": "Без неподдерживаемого фильтра",
    "empty_filter": "Без пустого фильтра", "filter_mixed": "Два языка без фильтра",
}
FILES = {
    "build_parse_prompt": "junkie/service.py, Service._plan",
    "search_arguments": "junkie/service.py, Service.query",
    "search_documents": "junkie/archive.py, Archive.search",
    "answer": "junkie/service.py, Service._finish",
    "metadata": "junkie/archive.py, junkie/rules.py",
    "parse_query": "junkie/prompts/query.txt",
    "choose": "junkie/prompts/choose.txt",
    "build_answer_prompt": "junkie/service.py, подготовка входа choose",
    "search_documents.rank": "junkie/archive.py, Archive.search",
}


def explain(evidence):
    if "offset" in evidence and "terms" in evidence:
        return (f"В файле {inline(evidence['candidate'])} рядом встретились основы "
                f"{inline(evidence['terms'])}. Позиция первого совпадения в индексе {evidence['offset']}.")
    if "replayed" in evidence:
        if evidence["path"].endswith("/output_sha256"):
            return ("Сразу после вызова модель вернула JSON с хешем " + inline(evidence["replayed"]) +
                    ". У записанного результата шага " + inline(evidence["recorded"]) + ".")
        return f"В записи {inline(evidence['recorded'])}. На тех же входах код вернул {inline(evidence['replayed'])}."
    if "before_count" in evidence:
        return (f"Число файлов после фильтрации в исходном запуске {evidence['before_count']}, "
                f"после замены {evidence['after_count']}.")
    if "new_logit" in evidence:
        return (f"Оценки BGE для исходного и нового кандидата {evidence['old_logit']:.3f} "
                f"и {evidence['new_logit']:.3f}. Новые совпадения {inline(evidence['new_terms'])}. "
                + (f"Минимальное расстояние между совпадениями в токенах {evidence['gap']}."
                   if evidence.get("gap") is not None else "Совпадения в заголовке и описании " + inline(evidence["header_hits"]) + "."))
    if "versions" in evidence:
        return "Найденные версии " + inline(evidence["versions"]) + "."
    if "closest" in evidence:
        groups = [f"«{words[0]}» ({count})" for words, count in
                  zip(evidence["concepts"], evidence["document_counts"], strict=True)]
        text = "Число файлов по группам слов " + ", ".join(groups) + "."
        if evidence["closest"]:
            doc, pair = min(evidence["closest"].items(), key=lambda item: item[1]["distance"])
            text += f" Ближайшие упоминания в {doc}, позиция {pair['offset']} в токенах индекса."
        return escape(text)
    if "recovered_terms" in evidence:
        return "После извлечения появились слова " + inline(evidence["recovered_terms"]) + "."
    if "matches" in evidence:
        if evidence.get("outside_history"):
            return ("И в прошлом, и в текущем ответе поиска был " + inline(", ".join(evidence["matches"])) + ". "
                    "В текущей выдаче слово есть ещё в " + inline(", ".join(evidence["outside_history"])) +
                    ". В прошлом ответе этого файла не было.")
        return "Совпадения " + inline(evidence["matches"]) + "."
    return ""


def table_row(name, action, ids):
    return f"| {name} | {inline(action)} | {inline(', '.join(ids) or 'пусто')} |"


def markdown(trace, report):
    step = report["root_step"]
    lines = ["# Разбор " + inline(trace["trace_id"]), "", inline(trace["session"]["query"]), ""]
    if report["complaint"]:
        lines += ["Жалоба " + inline(report["complaint"]), ""]
    if report["plan"].get("query_only"):
        if report["plan"].get("fallback"):
            lines += ["Для определения цели взяли сохранённый ответ по запросу без текста жалобы.", ""]
        else:
            lines += ["Использован сохранённый разбор запроса. Модель не видела текст жалобы.", ""]
    if step:
        lines += ["Вероятный шаг " + inline(step), ""]
    else:
        lines += ["Причина не установлена.", ""]
    findings = sorted(report["findings"], key=lambda item: item["status"] != "probable")
    for item in findings:
        if item["status"] == "unresolved":
            lines += ["Дополнительная проверка" if step else "Проверили шаг " + inline(item["step"]), ""]
        lines += [escape(item["reason"]), ""]
        details = explain(item["evidence"])
        if details:
            lines += [details, ""]
        if original_hit := item["evidence"].get("original_fragment"):
            lines += [explain(original_hit), ""]
    if report["location"]:
        lines += ["Проверяем " + inline(", ".join(report["target"]["ids"])) + ". "
                  + LOCATION[report["location"]], ""]
    if "result_doc_ids" in trace["final"]:
        original = trace["final"]
        lines += ["## Что проверили", "", "| Запуск | Действие | Документы по порядку |",
                  "| --- | --- | --- |", table_row("Запись", original["action"], original["result_doc_ids"])]
        for trial in report["trials"]:
            row = trial["after"]
            action = row["action"] if row else "до выбора"
            ids = row["result_doc_ids"] if row else trial["ids"]
            lines.append(table_row(LABELS[trial["kind"]], action, ids))
        lines.append("")
    if report["before"]:
        lines += ["Локальный повтор совпал с исходным запуском.", ""]
    if report.get("recommendation"):
        lines += ["Первым стоит проверить вариант «" + LABELS[report["recommendation"]] + "».", ""]
    if test := report.get("date_test"):
        def result(key):
            return "пропускает" if test[key] else "исключает"

        lines += [f"Проверили границу на тестовой записи с датой загрузки {test['uploaded_at']}. "
                  f"Фильтр из трейса её {result('original')}, предложенный фильтр {result('proposed')}.", ""]
    if any(t.get("scope") == "candidates" for t in report["trials"]):
        lines += ["С другим списком кандидатов нужен новый вызов `choose`. Итог для него неизвестен.", ""]
    if any(t["kind"] == "selection" for t in report["trials"]):
        lines += ["Подставили ID вместо ответа модели. Проверили доступность файла. Выбор модели с новым контекстом остаётся открытым.", ""]
    parsed = trace["spans"].get("parse_query", {}).get("output")
    if parsed:
        lines += ["План `/spans/parse_query/output` " + inline(parsed), ""]
    for t in report["trials"]:
        if t.get("change"):
            lines += [LABELS[t["kind"]] + " " + inline(t["change"]), ""]
    if report["before"] and report["before"]["attempts"]:
        for i, attempt in enumerate(report["before"]["attempts"], 1):
            lines += [f"Поиск {i}. Файлов после фильтрации {attempt['after_filters']}. "
                      f"Первая страница {inline(', '.join(attempt['ids']) or 'пусто')}.", ""]
    if trace["spans"].get("choose"):
        lines += ["Решение `/spans/choose/output` " + inline(trace["spans"]["choose"].get("output")), ""]
    if not report["findings"]:
        lines += [report["observation"], ""]
    filters = report.get("filter_checks")
    if filters:
        lines += ["Повторили только поиск. Каждый раз убирали одно условие из исходного запроса.", "",
                  "| Убрали | Прошли фильтры | Первая страница |", "| --- | ---: | --- |"]
        for row in filters:
            page = inline(", ".join(row["page"]) or "пусто")
            lines.append(f"| {inline(row['removed'])} | {row['remaining']} | {page} |")
        lines += ["", "Появление файлов ещё не говорит об их соответствии запросу.", ""]
    lines += ["## Что проверить дальше", ""]
    if step in FILES:
        source = FILES[step]
        if report.get("divergence", "").endswith("/output_sha256"):
            source = "junkie/service.py, Service._model"
        if step == "metadata" and any(t["kind"] == "pdf_repair" for t in report["trials"]):
            source = "eval/ingestion/source_text.py, junkie/archive.py"
        elif step == "metadata":
            source = "junkie/prompts/query.txt, junkie/rules.py"
        lines += ["Код " + inline(source), ""]
    for item in findings:
        if not step or item["status"] == "probable":
            lines += [escape(item["next"]), ""]
    if filters:
        returned = [r["removed"] for r in filters if r["page"]]
        if len(returned) == 1:
            lines += [f"Проверить условие {inline(returned[0])} в плане и в индексе. "
                      "Только без него поиск вернул файлы.", ""]
        else:
            lines += ["Сверить сочетание условий с запросом и полями индекса.", ""]
    elif not report["findings"] and not report["missing"]:
        lines += ["Уточнить ожидаемое действие или ID файла, который искал пользователь.", ""]
    for missing in report["missing"]:
        lines += [escape(missing) + ".", ""]
    return "\n".join(lines).rstrip() + "\n"


def search_markdown(trace, report):
    check = report["search"]
    lines = ["# Разбор " + inline(trace["trace_id"]), "", inline(trace["session"]["query"]), ""]
    if report["complaint"]:
        lines += ["Жалоба " + inline(report["complaint"]), ""]
    lines += [check["reason"], ""]
    if check["before"]:
        lines += ["Вход `/calls/0/arguments` " + inline(trace["calls"][0]["arguments"]), ""]
        if check["scope"] == "page":
            ids = check["before"]["result_doc_ids"]
            lines += ["Исходная выдача " + inline(", ".join(ids) or "пусто"), ""]
    if check["after"]:
        lines += ["Замена в фильтре " + inline(check["change"]), "",
                  "Поиск вернул " + inline(", ".join(check["after"]["result_doc_ids"]) or "пусто"), ""]
    if check["kind"] == "filename":
        lines += ["Проверить запасной поиск по имени при одной опечатке. При нескольких совпадениях нужен выбор.", ""]
    elif check["kind"] == "year":
        lines += ["Сверить с командой, какой год брать, когда указаны только день и месяц.", ""]
    elif check["before"] and "uploaded_at" in trace["calls"][0]["arguments"]["filters"]:
        lines += ["Если команда берёт год обращения, повторите с `--year-policy current`.", ""]
    lines += ["Проверка ограничена поиском в `junkie/archive.py`. Кто сформировал аргументы, по этой записи неизвестно."]
    return "\n".join(lines) + "\n"
