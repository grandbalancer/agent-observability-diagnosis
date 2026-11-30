# Диагностика сбоя агента

- Разбор `e92ebae3dfce46b8a42f3ff62464ef51`
- Трейс `8b9236e23e874a5c8fcf8281b9e88ae8`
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

[Сохранённые значения](../../../traces/S08.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `87648c724b736093c80efa652a9ae0a0bb3c566b763edcb5807d3bf33c2ed8d7`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8afc1e6269139b2749a344cd9dc0508653317ad1643023207553a18585d38b47`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `cf8d4246626c812fb0da15d5dfd56ae5cda2652bcfa056ce235486e528c21ae2`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `373fe1eb70b323db85e0d492dea1e4f5ab4083d3bb73e8bc6a9c0458c143c9c1`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `155c7e12dbd284f13f0dcfc48bb35a110cf6acc66f8f13286c900c9e100abc84`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d0805d6d7a0962a7bc84806ed296071161b07a526db73b25474e9bd28bfd5473`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `9adab39937f2411fed0e4283aee6b56e4f5b9e1c96ec1c1c039d9f78abad593e`)

[Журнал повторов](../../../predictions.jsonl)
