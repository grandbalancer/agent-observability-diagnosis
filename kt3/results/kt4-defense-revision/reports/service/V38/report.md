# Диагностика сбоя агента

- Разбор `dac1d2047a0b43529fb2aa07862a3d78`
- Трейс `6fd5b180a22647f7b1f55368c293f3be`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `insufficient_data`

Не хватает `index_snapshot`, `source_access`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V38.json)

- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `74af4e2812f80198cf52cefe1598327ad3a7bc3864e32623692c83ccdf2bd185`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `1d4d23925e05466a2415f1c04edfe4886c0d10ff25ffd428347cd03ff8d6585a`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `22f185a3cb9a42ef838c84f78de39f7eed0b2eee8a2431569217a1d8d0bf1181`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `301463d6d479ffe82193358b53939f0a2cf21b796d7e6cf63c2425df58d5cb4f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1987.95 | 0.000896 |
| 2 | tool / search_documents / probable | 1503.31 | 0.000706 |
| 3 | tool / search_documents / probable | 1463.86 | 0.000736 |
| Консенсус | tool / search_documents / probable | 4955.12 | 0.002338 |

Один запуск, мс: среднее 1651.705875, min–max 1463.855542–1987.949042, σ 238.304880.

Один запуск, USD: среднее 0.000779, min–max 0.000706–0.000896, σ 0.000083.

[Журнал повторов](../../../predictions.jsonl)
