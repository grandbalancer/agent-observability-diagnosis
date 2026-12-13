"""Отчёт по одной жалобе. Подробные данные каждого повтора остаются в JSON."""

from html import escape

from .report import LOCATION, inline

LABELS = {
    "mixed": "Два языка", "translation": "Перевод", "pdf_repair": "Склейка букв",
    "pdf_repair_translation": "Склейка и перевод", "selection": "Подстановка выбора",
    "checklist": "Поиск списка задач", "year": "Год обращения", "duplicate": "Без дублирования",
    "extra_filter": "Без лишнего фильтра", "explicit": "Условие из запроса",
    "filename": "Имя из запроса", "unsupported_filter": "Без неподдерживаемого фильтра",
    "empty_filter": "Без пустого фильтра", "filter_mixed": "Два языка без фильтра",
}
FILES = {
    "metadata": "junkie/archive.py, junkie/rules.py",
    "parse_query": "junkie/prompts/query.txt",
    "choose": "junkie/prompts/choose.txt",
    "build_answer_prompt": "junkie/service.py, подготовка входа choose",
    "search_documents.rank": "junkie/archive.py, Archive.search",
}


def explain(evidence):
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
    lines += ["## Что проверить дальше", ""]
    if step in FILES:
        source = FILES[step]
        if step == "metadata" and any(t["kind"] == "pdf_repair" for t in report["trials"]):
            source = "eval/ingestion/source_text.py, junkie/archive.py"
        elif step == "metadata":
            source = "junkie/prompts/query.txt, junkie/rules.py"
        lines += ["Код " + inline(source), ""]
    for item in findings:
        if not step or item["status"] == "probable":
            lines += [escape(item["next"]), ""]
    if not report["findings"] and not report["missing"]:
        lines += ["Уточнить ожидаемое действие или ID файла, который искал пользователь.", ""]
    for missing in report["missing"]:
        lines += [escape(missing) + ".", ""]
    return "\n".join(lines).rstrip() + "\n"
