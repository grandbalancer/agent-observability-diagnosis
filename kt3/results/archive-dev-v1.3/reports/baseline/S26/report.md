# Диагностика сбоя агента

- Разбор `d7cf48238a0a4d1992e61ed821cb011c`
- Трейс `e0edbebcf50a479192ec7373d3de00e8`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден.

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

[Сохранённые значения](../../../traces/S26.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `3b19977f3c738d95d80b5bcdf05f4a530c47a389829f7222e00f4bd3e5eec2da`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `890d402c7bc702034dd8585d99148ff27fa9f4e0748e94d197b8dfe9e53dbbc6`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0b3553d7acd671827bf30149aef7c0a5c026bcb20f075cd8f13a4585c853d3a0`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `686591e6b6319c884f7489dafe60cd3080058d1f5bcd3302fe498361f4ce2930`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `0b42b7b65d7b51da3e1561387be9da202964fb91a3a300e93923770bbf967da1`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `0c74010c56f9da6aeb4b44525075c7f241c4433cfc4b8d469afbcb8b8ca229b5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0289d9fef7bd661df1fa0d2107c3c1aeb62596e9e059f521d13ed3659f779906`)

[Журнал повторов](../../../predictions.jsonl)
