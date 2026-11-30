# Диагностика сбоя агента

- Разбор `94f2124b25f8451f9f6bb04fa99a7870`
- Трейс `43f049ac07ce43b4af5e704e8f5ee358`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S09.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `a4c75bf147a3df0a5696b8403b9daaac85aaf72585c35b1249f9b3bfe5a8f4ba`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `fc6850874ba463d08cbe76bd922c24dc55b39f89ee9061c978bab7527640ae23`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `16385e0faee0c80e7906145b066db004e56ead66f6adac4db30bcc3a07f4dc2b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `72c77f9132b58416165a0bad2f666d7fb0da6df5d501732b64ce318d2ac16b10`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `4a60470bb33333d954c66d84acf489f9f22c5049f358e413dd71f9417ceac0a7`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ea5a002789d993f8bf0f63cf983499b194f713a42defa4fab63cef1517c5ef51`)

[Журнал повторов](../../../predictions.jsonl)
