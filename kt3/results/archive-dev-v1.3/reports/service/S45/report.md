# Диагностика сбоя агента

- Разбор `e8cb62c435be402ca02baf2a8c2a56d2`
- Трейс `f19404b0bd1f4a599c49603692b755d8`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S45.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `6c981ff1db0ee2a0361cac8a0d66e52c62483caa18a5c3fd4c4673123178b3d1`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b218b74102fa84ef2bc57887ae30415c30b2054f2a927c2c6525fa9296ba5615`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `9ecab842ae95795df1bad8b3de4d9dd5e785cf0eab36937d8c9564b7b6089c06`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `4321a7029a78fe1d37ca88f91a2001512fd44fe21feb0715abf01b28981c2749`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f579026fdc3674a392150aa23ceff5069909a793e51b0ea4456acf6e098910c6`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `4f2abf58b117190e1197810c565fc1d44c78b55f71f2c6a9390db9507af3fadd`)

[Журнал повторов](../../../predictions.jsonl)
