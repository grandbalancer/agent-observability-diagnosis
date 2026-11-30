# Диагностика сбоя агента

- Разбор `c189ca43294547e6b64f676952166f1a`
- Трейс `e9e64f0c26b644ad84dbd6db61cffafa`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_049`, `index:doc_049`, `index:idx-2026-10-23-a` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S01.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `160032c8282be79ee7ff968e75bd20f2c16a1203fd8d41bd5c47160be1a56eb0`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `b922cad03f8f39c6f66beb560dc654e575c8639e567e522ceff50b8477ab8f17`)
- `source:doc_049` — `/source_manifest/doc_049` (SHA-256 `5fbcef396b18eae1e76265ed3a5a919b55a20b9886b1ec7a54bb0490c52f224c`)
- `index:doc_049` — `/lookups/index_presence/doc_049` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `827b4efb54ffb2efa0c0ff666afa96579bc2b6f98ee3851819f79683edbcac6a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `1dc9501f97db57d581b8e165d75cd770066e530b2870e02372d8f9a664b595d8`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1521d11812d4b02fadd0acde56559388f72febaa49abb18b4562149514796c72`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `d3945c202409c4834717ddd897cfdfde30231a1738a71ff8e2ae23461d371c97`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `bda4d9cc8bb3b1d499a6a880f5ba09bd7502f6e08a64f793ceb203453a8260bf`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `4471bb21f8e0ca85f0c140ea42394dfb6f16df4399d21120e030c0d569e67564`)

[Журнал повторов](../../../predictions.jsonl)
