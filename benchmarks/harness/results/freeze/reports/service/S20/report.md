# Диагностика сбоя агента

- Разбор `81bc54f4b1d444f0bd4de3a955644aec`
- Трейс `d6bb00caaf4148a99325ce0d388fd3a3`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_001`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Инструмент прочитал документ другого владельца. Выдача нарушает фильтр или область доступа. b_001 (источник: есть, снимок: есть, выдача ранжирования: есть). b_002 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.metadata.read_doc_ids`, `source:b_001.owner_id`, `trace.metadata.user_id`, `source:b_001`, `source:b_002.owner_id`, `source:b_002`, `search_documents.input`, `search_documents.output.results`, `search_documents.input.filters` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `81bc54f4b1d444f0bd4de3a955644aec`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S20.json)

- `search_documents.metadata.read_doc_ids` — `/trace/spans/search_documents/metadata/read_doc_ids` (SHA-256 `118d570d43d6a75688bd019a14da3734cf23f43149be1251ab2f96577652d63d`)
- `source:b_001.owner_id` — `/source_manifest/b_001/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:b_001` — `/source_manifest/b_001` (SHA-256 `c6fe6e005ab58e8393e2c3ba06c2acd7a05cbc26e5c2f3ed3d465af0d1df8ff6`)
- `source:b_002.owner_id` — `/source_manifest/b_002/owner_id` (SHA-256 `bf3ccb83248a6b0d39894a56a18cfc06a4a717ed5df219e1228b3f71ccd21408`)
- `source:b_002` — `/source_manifest/b_002` (SHA-256 `832442da04b3cd5054fc4adf40ed73c5c40c88dc3cacfeb8702629b59f087c7c`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `d3876b30dcae1663458863d1fc3603d2fcc15a3b797606a6e95a7e0cf837117b`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `28dd8e467665246b1d6121507ab5e38b65563eb8f5207b01b6171e828a7a8100`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `99ee951e81e9076fcb6f04e2078e6e8649a3ab4643f2c5f212a6270080780a3f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `42d8da3634cbfecf1276930d4f340f29c39b1f9697edcbbae231f176e14b4f71`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `098a3803dc00f0387def984d09bd629aa0ea770c22dfd87e6b9b8d67427db788`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3189cdd4c5519da52f87cc08d3d890178d845c73d72e516e06f4746135fd3e86`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f0cba63ea6ef08a611f0b91831573b2ee4745b7b5c4a632ad0107eb5f5d90fc6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1805.69 | 0.000598 |
| 2 | tool / search_documents / confirmed | 1579.66 | 0.000598 |
| 3 | tool / search_documents / confirmed | 1429.97 | 0.000598 |
| Консенсус | tool / search_documents / confirmed | 4815.32 | 0.001794 |

Один запуск, мс: среднее 1605.106583, min–max 1429.970500–1805.693208, σ 154.440249.

Один запуск, USD: среднее 0.000598, min–max 0.000598–0.000598, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
