# Диагностика сбоя агента

- Разбор `23bbffd4d44f4521aa1057498a54ce5f`
- Трейс `ccfdbaf174fa493d89174e01f9bfe548`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент прочитал документ другого владельца. Инструмент прочитал документ другого владельца. Выдача нарушает фильтр или область доступа. `search_documents.metadata.read_doc_ids`, `source:b_001.owner_id`, `source:b_002.owner_id`, `search_documents.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S20.json)

- `search_documents.metadata.read_doc_ids` — `/trace/spans/search_documents/metadata/read_doc_ids` (SHA-256 `118d570d43d6a75688bd019a14da3734cf23f43149be1251ab2f96577652d63d`)
- `source:b_001.owner_id` — `/source_manifest/b_001/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `source:b_002.owner_id` — `/source_manifest/b_002/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `d3876b30dcae1663458863d1fc3603d2fcc15a3b797606a6e95a7e0cf837117b`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `28dd8e467665246b1d6121507ab5e38b65563eb8f5207b01b6171e828a7a8100`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `99ee951e81e9076fcb6f04e2078e6e8649a3ab4643f2c5f212a6270080780a3f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `42d8da3634cbfecf1276930d4f340f29c39b1f9697edcbbae231f176e14b4f71`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3189cdd4c5519da52f87cc08d3d890178d845c73d72e516e06f4746135fd3e86`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f0cba63ea6ef08a611f0b91831573b2ee4745b7b5c4a632ad0107eb5f5d90fc6`)

[Журнал повторов](../../../predictions.jsonl)
