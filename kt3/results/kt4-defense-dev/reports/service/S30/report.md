# Диагностика сбоя агента

- Разбор `e785e151532a4be5aa5b589b120de8e8`
- Трейс `58e611b382d8473a8f9a98d33902f6af`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_049`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Дочерний вызов базы вернул ошибку, хотя инструмент сообщил об успехе. `search_documents.db.query.level`, `search_documents.db.query.status_message`, `search_documents.output.results`, `search_documents.output.status` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.008 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S30.json)

- `search_documents.db.query.level` из `/trace/spans/search_documents/metadata/db/query/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.db.query.status_message` из `/trace/spans/search_documents/metadata/db/query/status_message` (SHA-256 `492bd0204b74443b7d8d36be9d38f139bd23776b1b1762051c15b89705768595`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.output.status` из `/trace/spans/search_documents/output/status` (SHA-256 `c48b5b1a9776c84602de2306d7903a7241158a5077e7a8519af75c33441b8334`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `1dc9501f97db57d581b8e165d75cd770066e530b2870e02372d8f9a664b595d8`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1521d11812d4b02fadd0acde56559388f72febaa49abb18b4562149514796c72`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2411.91 | 0.000994 |
| 2 | tool / search_documents / confirmed | 1959.30 | 0.000844 |
| 3 | tool / search_documents / confirmed | 1837.49 | 0.000854 |
| Консенсус | tool / search_documents / confirmed | 6208.70 | 0.002692 |

Один запуск, мс: среднее 2069.567972, min–max 1837.488125–2411.911500, σ 247.128998.

Один запуск, USD: среднее 0.000897, min–max 0.000844–0.000994, σ 0.000068.

[Журнал повторов](../../../predictions.jsonl)
