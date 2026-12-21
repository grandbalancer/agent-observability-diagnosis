# Диагностика сбоя агента

- Разбор `9a3d2ab383db455b90205fe125c80636`
- Трейс `7c210db56bd34b77955b3108018a4be9`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_033`, фильтры `{'format': 'pdf'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S24.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `177f555012fa9da50439d6c3c2dde2ca34ff45426ccf98f0cc0a3a2da3ba1885`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.23 | 0.000000 |
| 2 | — / — / unresolved | 1.04 | 0.000000 |
| 3 | — / — / unresolved | 0.90 | 0.000000 |
| Консенсус | — / — / unresolved | 3.16 | 0.000000 |

Один запуск, мс: среднее 1.054917, min–max 0.896833–1.232834, σ 0.137887.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
