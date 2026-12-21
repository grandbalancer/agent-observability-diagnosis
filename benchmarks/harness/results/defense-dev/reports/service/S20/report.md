# Диагностика сбоя агента

- Разбор `d18e5968fd3d489c9668939826715feb`
- Трейс `0163feab85884fc5b4c517943486e6d3`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_001`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент прочитал документ другого владельца. Выдача нарушает фильтр или область доступа. `b_001` в источнике есть, в индексе есть, в выдаче ранжирования есть. `b_002` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.metadata.read_doc_ids`, `source:b_001.owner_id`, `trace.metadata.user_id`, `source:b_001`, `source:b_002.owner_id`, `source:b_002`, `search_documents.input`, `search_documents.output.results`, `search_documents.input.filters` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S20.json)

- `search_documents.metadata.read_doc_ids` из `/trace/spans/search_documents/metadata/read_doc_ids` (SHA-256 `118d570d43d6a75688bd019a14da3734cf23f43149be1251ab2f96577652d63d`)
- `source:b_001.owner_id` из `/source_manifest/b_001/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:b_001` из `/source_manifest/b_001` (SHA-256 `c6fe6e005ab58e8393e2c3ba06c2acd7a05cbc26e5c2f3ed3d465af0d1df8ff6`)
- `source:b_002.owner_id` из `/source_manifest/b_002/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `source:b_002` из `/source_manifest/b_002` (SHA-256 `832442da04b3cd5054fc4adf40ed73c5c40c88dc3cacfeb8702629b59f087c7c`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `d3876b30dcae1663458863d1fc3603d2fcc15a3b797606a6e95a7e0cf837117b`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `28dd8e467665246b1d6121507ab5e38b65563eb8f5207b01b6171e828a7a8100`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `99ee951e81e9076fcb6f04e2078e6e8649a3ab4643f2c5f212a6270080780a3f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `42d8da3634cbfecf1276930d4f340f29c39b1f9697edcbbae231f176e14b4f71`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `098a3803dc00f0387def984d09bd629aa0ea770c22dfd87e6b9b8d67427db788`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `3189cdd4c5519da52f87cc08d3d890178d845c73d72e516e06f4746135fd3e86`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f0cba63ea6ef08a611f0b91831573b2ee4745b7b5c4a632ad0107eb5f5d90fc6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1422.66 | 0.000568 |
| 2 | tool / search_documents / confirmed | 1366.89 | 0.000568 |
| 3 | tool / search_documents / confirmed | 1210.17 | 0.000568 |
| Консенсус | tool / search_documents / confirmed | 3999.72 | 0.001704 |

Один запуск, мс: среднее 1333.239986, min–max 1210.171542–1422.661417, σ 89.952128.

Один запуск, USD: среднее 0.000568, min–max 0.000568–0.000568, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
