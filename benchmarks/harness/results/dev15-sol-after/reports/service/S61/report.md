# Диагностика сбоя агента

- Разбор `7e31a28d4a5c437e8d8da650244b7a7f`
- Трейс `b61684e94da246ee83c03c075ea72d46`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_002`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. doc_002 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.output.results[doc_002].source`, `source:doc_002`, `source:doc_002.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.008 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `7e31a28d4a5c437e8d8da650244b7a7f`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S61.json)

- `search_documents.output.results[doc_002].source` — `/trace/spans/search_documents/output/results/0/source` (SHA-256 `17b8bbe5a2863f8e4567f666fa7989ada030968bc3319551b6c86c514c366482`)
- `source:doc_002` — `/source_manifest/doc_002` (SHA-256 `39d1e67c5a59acd0a7d6a3bfe8b7a85007153b8f74afad61d60e7e3cfc7cb5a8`)
- `source:doc_002.path` — `/source_manifest/doc_002/path` (SHA-256 `0419fde923242d8cfdae910fdd5fb44c8c70b0716be6a34675d9d3ffed893896`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `216253867b5f414088a9ee4c696b1484d9b845cbd6aff1bb6c9e5535d4ab8d1d`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `f02d1af1be18413c0a1ae7f7c716837e7ca794323eca637ab176b93e4cf332e3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1f98d76e832d3a49d7e5e53b1d2718ed10d6a34dd1d8840ec48f996a62732125`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c4810aefef73947b7899b489d38ccdfb7b882070e8b159d443303a56448c801c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `24664251c374c67bea600f6bd5878cbdccd363c85e12af3566f2928b5e3cac5e`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `36c66374deb8c08f2b88416bcf1c8ab86868d4d8c0de1fa9e64ef44119c4b015`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1835.41 | 0.000594 |
| 2 | tool / search_documents / confirmed | 1998.41 | 0.000594 |
| 3 | tool / search_documents / confirmed | 1507.79 | 0.000594 |
| Консенсус | tool / search_documents / confirmed | 5341.61 | 0.001782 |

Один запуск, мс: среднее 1780.536027, min–max 1507.793541–1998.409125, σ 204.016176.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
