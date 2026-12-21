# Диагностика сбоя агента

- Разбор `3d7bfd02f51a4f899c08c18f9408b571`
- Трейс `8b32cdef7fdf4aa59c40ecf442fabc5e`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `3d7bfd02f51a4f899c08c18f9408b571`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S32.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4b01069bb7dccba4cfe84690ca62978d14264ed5e4b31597ae11c8ba2696f19c`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `213e0591fb3e26b68065abc21aa9c2fe17fbadd92ef86473846a8ccdf60b06c7`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `56ae86d6f8d7d531650513462d86e53de504ac05c35e21101609117672fe94fb`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `323917c70dbc15af088529318890e93baa82a3793a6b67074cb2c1cee13e854c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `f4aa002e6991e36d9761035aa8693da96d180a0a72b4b5fd17aec79c3639e601`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e469a0d10516f3eb088690f0d57218d59e5c6bb49845399d9bc1e39583e58804`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1404.29 | 0.000582 |
| 2 | tool / search_documents / confirmed | 1352.90 | 0.000582 |
| 3 | tool / search_documents / confirmed | 1303.83 | 0.000582 |
| Консенсус | tool / search_documents / confirmed | 4061.02 | 0.001746 |

Один запуск, мс: среднее 1353.673583, min–max 1303.827917–1404.291750, σ 41.017825.

Один запуск, USD: среднее 0.000582, min–max 0.000582–0.000582, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
