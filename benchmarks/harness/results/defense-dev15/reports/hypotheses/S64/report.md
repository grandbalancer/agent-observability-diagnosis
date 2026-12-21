# Диагностика сбоя агента

- Разбор `09641e31d1094b089415a08c112be54e`
- Трейс `1fc777bc984b4f539cf4cdb672e3155c`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S64.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `e2b25c9ff8026a7ba1d0b9506e76056572c4ab49aa0a7fe8460af674c80f2500`)
- `parse_query.output.search_text` из `/trace/spans/parse_query/output/search_text` (SHA-256 `4c847f4adc8c9daa99f989e44a1814d45be0180ce54cb1fdd70a468b83e646aa`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `b9fee57932d1d6d8a49f55915737b69f2e228cc69de9b03f4854ca4ff0be568c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `06ccc9404d3bf84ceb02afb81fba0c3a1b8224f18176429c62276e252359b45d`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `b4d7b7928331a8b105f1dcae0acc8a9b08ba60df668c54e83d4dc84218bf0288`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `b9fee57932d1d6d8a49f55915737b69f2e228cc69de9b03f4854ca4ff0be568c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1491.13 | 0.000774 |
| 2 | model / parse_query / probable | 2687.52 | 0.000944 |
| 3 | model / parse_query / probable | 1609.27 | 0.000814 |
| Консенсус | model / parse_query / probable | 5787.93 | 0.002532 |

Один запуск, мс: среднее 1929.308875, min–max 1491.132333–2687.521875, σ 538.302570.

Один запуск, USD: среднее 0.000844, min–max 0.000774–0.000944, σ 0.000073.

[Журнал повторов](../../../predictions.jsonl)
