# Диагностика сбоя агента

- Разбор `8ee3b8e93e894b7fb92f18d058bab7eb`
- Трейс `86cd2f38aaa944039237e77f674cc579`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S32.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4b01069bb7dccba4cfe84690ca62978d14264ed5e4b31597ae11c8ba2696f19c`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `213e0591fb3e26b68065abc21aa9c2fe17fbadd92ef86473846a8ccdf60b06c7`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `56ae86d6f8d7d531650513462d86e53de504ac05c35e21101609117672fe94fb`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `f4aa002e6991e36d9761035aa8693da96d180a0a72b4b5fd17aec79c3639e601`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e469a0d10516f3eb088690f0d57218d59e5c6bb49845399d9bc1e39583e58804`)

[Журнал повторов](../../../predictions.jsonl)
