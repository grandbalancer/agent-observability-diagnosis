# Диагностика сбоя агента

- Разбор `226a74db7e7a47e59021fddaf3bb8fee`
- Трейс `59b852d7df294f579c98c5da5c7810bb`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.output.results`, `source:format`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S16.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `3c4a5f2da40f5f287d3a225f682098c8a9c27c5e61ea717e8975069c3ebfc29c`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `5ef750ea9a97de1d7ddf552a493f0ea46c97974c30c798363f0ea964b91efe2f`)
- `source:format` — `/lookups/source_formats` (SHA-256 `ce2be6882d5a05a37a6b34c8f4e2835295af0f6fc9a75ad9df93d218f506d1a0`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `1f51d556699fd925afb1a0f03fc51cf0c29c457f3fd52232b14bf2a1d83eb96b`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

[Журнал повторов](../../../predictions.jsonl)
