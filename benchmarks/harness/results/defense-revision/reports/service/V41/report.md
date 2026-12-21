# Диагностика сбоя агента

- Разбор `d6254aef20634e7689caceb29c634d7a`
- Трейс `342542c778944fc2937faeae76342c40`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Дочерний вызов базы вернул ошибку, хотя инструмент сообщил об успехе. `search_documents.db.query.level`, `search_documents.db.query.status_message`, `search_documents.output.results`, `search_documents.output.status` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V41.json)

- `search_documents.db.query.level` из `/trace/spans/search_documents/metadata/db/query/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.db.query.status_message` из `/trace/spans/search_documents/metadata/db/query/status_message` (SHA-256 `492bd0204b74443b7d8d36be9d38f139bd23776b1b1762051c15b89705768595`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.output.status` из `/trace/spans/search_documents/output/status` (SHA-256 `c48b5b1a9776c84602de2306d7903a7241158a5077e7a8519af75c33441b8334`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d54ede73ffcf959215298437ff1aaf394b5398a4c0f7ed1febc0ce8d2b27d64e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a13d660fd9a53d0d35c2cdcd925febb42512968a106325178dfdb220a4b9e59f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1683.58 | 0.000846 |
| 2 | tool / search_documents / probable | 1908.60 | 0.000926 |
| 3 | tool / search_documents / probable | 1436.10 | 0.000756 |
| Консенсус | tool / search_documents / probable | 5028.27 | 0.002528 |

Один запуск, мс: среднее 1676.091361, min–max 1436.096958–1908.600333, σ 192.971299.

Один запуск, USD: среднее 0.000843, min–max 0.000756–0.000926, σ 0.000069.

[Журнал повторов](../../../predictions.jsonl)
