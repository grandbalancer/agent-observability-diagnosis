# Диагностика сбоя агента

- Разбор `de7e62b4374c49a1a8fff97a2fc4d076`
- Трейс `fb822278e321458e9f16f0eb3add1d8e`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_052`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `de7e62b4374c49a1a8fff97a2fc4d076`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S51.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `98bab70a86a7cb10d28a72e11b24411e14b62cbd795455ebff526221414c5f7d`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `f6f45398906a34239d9ca24e222f41d6ebea255bb581056639527b07d03e22b4`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8eef35ad747c5c73c5b5b8de4de1d92883f1bd7fafc115bdaa41ed09b756bd19`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `9566461a32e40007469fab5b46f13b49d6e42cc822de6328c2357b73e65bdfe9`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1226.08 | 0.000592 |
| 2 | tool / search_documents / confirmed | 1560.69 | 0.000592 |
| 3 | tool / search_documents / confirmed | 1373.07 | 0.000592 |
| Консенсус | tool / search_documents / confirmed | 4159.84 | 0.001776 |

Один запуск, мс: среднее 1386.612264, min–max 1226.077000–1560.691834, σ 136.941248.

Один запуск, USD: среднее 0.000592, min–max 0.000592–0.000592, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
