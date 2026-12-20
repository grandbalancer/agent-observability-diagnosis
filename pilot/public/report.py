"""Показать, на каком шаге изменился результат открытого запуска Junkie."""
import argparse
import json
from pathlib import Path

from contrast import describe, outcome
from public_source import CODE


def find(file, trace_id, field):
    for row in map(json.loads, file.read_text().splitlines()):
        if field(row) == trace_id:
            return row
    raise ValueError("Нет запуска " + trace_id)


def explain(record, prediction):
    row = record["row"]
    if record["run"]["git_commit"] != CODE or outcome(row) != prediction["observed"]:
        raise ValueError("Версия или исходная выдача отличаются")
    query, *rest = row["trace"]["model_steps"]
    plan, tests = query["output"], prediction["tests"]
    yield "# Разбор поиска Junkie"
    yield f'Запрос `{record["session"]["query"]}`'
    yield f'Версия `{CODE[:7]}`, трейс `{row["trace_id"]}`.'
    if "filename" in tests or "application_form" in tests:
        yield ("Первым стоит проверить план поиска. Модель включила `verify_item`. "
               "По инструкции Junkie при поиске по имени или при запросе бланка эта проверка лишняя.")
    elif "year" in tests:
        yield ("Пользователь указал день загрузки без года. В плане другой год, чем в парсере Junkie. "
               "Проверяем гипотезу, что нужен год обращения.")
    else:
        yield "По этим двум правилам причина не установлена."
    yield "## Что видно в трейсе"
    yield f'План `{query["span_id"]}`. `{json.dumps(plan, ensure_ascii=False)}`'
    for call in row["trace"]["calls"]:
        if call["name"] == "search_documents":
            name = "Повтор при опечатке" if call.get("filename_fallback") else "Поиск"
            ids = ", ".join(call.get("result_ids", [])) or "пусто"
            yield f'{name} `{call["span_id"]}`. Результат `{ids}`.'
    for step in rest:
        yield f'Выбор `{step["span_id"]}`. Решение `{step["output"]["action"]}`.'
    yield "Исходный итог `" + describe(prediction["observed"]) + "`."
    for name, after in tests.items():
        yield "## Локальный повтор"
        yield ("Взяли год обращения." if name == "year" else "Изменили только `verify_item` на `false`.")
        if after is None:
            yield "Для продолжения нужен ответ модели с новым входом."
        elif after == prediction["observed"]:
            yield "Действие и состав выдачи остались прежними."
        else:
            yield "После замены получили `" + describe(after) + "`. Проверить соответствие файлов запросу."
        if name == "control":
            yield "Это контрольная проба. Для личных документов проверку сохраняем."
        else:
            yield "Место правки в `junkie/retrieval.py`, функция `normalize_search`."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("trace_id")
    args = parser.parse_args()
    record = find(args.records, args.trace_id, lambda r: r["row"]["trace_id"])
    forecast = find(args.predictions, args.trace_id, lambda r: r["trace_id"])
    print("\n\n".join(explain(record, forecast)))
