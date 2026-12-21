# Диагностика сбоя агента

- Разбор `1dc19ae079284482a2c8c69384882ed5`
- Трейс `a33c46b7db8b408f946c08ce9e3247c5`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_049`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Дочерний вызов базы вернул ошибку, хотя инструмент сообщил об успехе. `search_documents.db.query.level`, `search_documents.db.query.status_message`, `search_documents.output.results`, `search_documents.output.status` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `1dc19ae079284482a2c8c69384882ed5`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S30.json)

- `search_documents.db.query.level` — `/trace/spans/search_documents/metadata/db/query/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.db.query.status_message` — `/trace/spans/search_documents/metadata/db/query/status_message` (SHA-256 `492bd0204b74443b7d8d36be9d38f139bd23776b1b1762051c15b89705768595`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.output.status` — `/trace/spans/search_documents/output/status` (SHA-256 `c48b5b1a9776c84602de2306d7903a7241158a5077e7a8519af75c33441b8334`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `1dc9501f97db57d581b8e165d75cd770066e530b2870e02372d8f9a664b595d8`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1521d11812d4b02fadd0acde56559388f72febaa49abb18b4562149514796c72`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1344.32 | 0.000594 |
| 2 | tool / search_documents / confirmed | 1381.67 | 0.000594 |
| 3 | tool / search_documents / confirmed | 1643.67 | 0.000594 |
| Консенсус | tool / search_documents / confirmed | 4369.66 | 0.001782 |

Один запуск, мс: среднее 1456.552639, min–max 1344.318417–1643.666042, σ 133.185132.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
