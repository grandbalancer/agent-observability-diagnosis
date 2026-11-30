# Диагностика сбоя агента

- Разбор `518d05f89088451daaf27b115f9f3fd9`
- Трейс `34c76df115314c0b81ff7fb61848c62f`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.output.results`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S50.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `e2945b9ba1ca8bbe1057f43d64b81d22ff8970212f90c6a5415cdd7fbe9d9e7b`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `a4c75bf147a3df0a5696b8403b9daaac85aaf72585c35b1249f9b3bfe5a8f4ba`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `651af45c7c9201a29c3ac50e60f0dba3e1a42d89e01c6face06c64a2104100a9`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `990e365e0d68582919bfbb7e5c22a1e36b2ca520a6a026c9ca7681b43421e632`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4f0b0120a09ebb554def9483af052811e2dc46dbe421bb3edb51706b470bc24c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `1285451ff3c90b155fdc324d2fe6547e1d1d34bc0c309bf3f89c2689fdfe082a`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `11c50e149d0a3f1256be9094a4f4387d48d95777e1a5c9dfb6f9a5d647a40a3c`)

[Журнал повторов](../../../predictions.jsonl)
