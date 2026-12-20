# Диагностика сбоя агента

- Разбор `4955a5c1b2244bf68e2ea6522a8802fa`
- Трейс `22a0f95e2522445885d32dbe3f4ed34b`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S32.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4b01069bb7dccba4cfe84690ca62978d14264ed5e4b31597ae11c8ba2696f19c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `213e0591fb3e26b68065abc21aa9c2fe17fbadd92ef86473846a8ccdf60b06c7`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `56ae86d6f8d7d531650513462d86e53de504ac05c35e21101609117672fe94fb`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `323917c70dbc15af088529318890e93baa82a3793a6b67074cb2c1cee13e854c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f4aa002e6991e36d9761035aa8693da96d180a0a72b4b5fd17aec79c3639e601`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `e469a0d10516f3eb088690f0d57218d59e5c6bb49845399d9bc1e39583e58804`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 2883.44 | 0.000762 |
| 2 | tool / search_documents / probable | 2217.53 | 0.000922 |
| 3 | tool / search_documents / probable | 2087.36 | 0.000872 |
| Консенсус | tool / search_documents / probable | 7188.33 | 0.002556 |

Один запуск, мс: среднее 2396.109028, min–max 2087.355292–2883.444709, σ 348.671979.

Один запуск, USD: среднее 0.000852, min–max 0.000762–0.000922, σ 0.000067.

[Журнал повторов](../../../predictions.jsonl)
