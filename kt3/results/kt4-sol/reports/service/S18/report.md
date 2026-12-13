# Диагностика сбоя агента

- Разбор `cd18933b9c874c12ba48c1ffda80358e`
- Трейс `6e3a3cac5b2f471c87b8ccf3e9765e1b`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. Инструмент повторил вызов после ошибки аргументов. База получила другие аргументы, чем поисковый инструмент. doc_001 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_002 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_003 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_004 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_005 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.input`, `search_documents.output.results`, `source:doc_001`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_002`, `source:doc_003`, `source:doc_004`, `source:doc_005`, `search_documents[1].status_message`, `search_documents[2].input`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `cd18933b9c874c12ba48c1ffda80358e`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S18.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `c01f56fe9abdc669850413383afdaf6c44b64bead7cdb9de58a8b5cd5c57a471`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `5ef750ea9a97de1d7ddf552a493f0ea46c97974c30c798363f0ea964b91efe2f`)
- `source:doc_001` — `/source_manifest/doc_001` (SHA-256 `9493d96c229cc8ba5e107d8378c8864fee35573c870cc472d68798a76c4553e4`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `1238fe60a57d3e2f0f319b33cdf3b1476895901e1fdfcb20ebdeceb5610206e5`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` — `/source_manifest/doc_002` (SHA-256 `39d1e67c5a59acd0a7d6a3bfe8b7a85007153b8f74afad61d60e7e3cfc7cb5a8`)
- `source:doc_003` — `/source_manifest/doc_003` (SHA-256 `1a74474b97b0304b027ce2e1eea57ca4444f41c07f2212fb3df71d8535ee224e`)
- `source:doc_004` — `/source_manifest/doc_004` (SHA-256 `49d07f65b2df6ce22ba223e7485ceeec1c4d8d9c2c33cf1bbf3ff0a270db29eb`)
- `source:doc_005` — `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `search_documents[1].status_message` — `/trace/spans/search_documents/metadata/attempts/0/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents[2].input` — `/trace/spans/search_documents/metadata/attempts/1/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `fc6850874ba463d08cbe76bd922c24dc55b39f89ee9061c978bab7527640ae23`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `16385e0faee0c80e7906145b066db004e56ead66f6adac4db30bcc3a07f4dc2b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c81d7e8c453b7bfa725ee591a9a2543c6a46cc1d66d951d1369f79fa1df3989d`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `51068067782ce91d6dac8f8ca503bf0ffb55b71375af5bd08e7f8328a1560ebf`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 4152.20 | 0.000608 |
| 2 | tool / search_documents / confirmed | 1299.84 | 0.000608 |
| 3 | tool / search_documents / confirmed | 1350.45 | 0.000608 |
| Консенсус | tool / search_documents / confirmed | 6802.49 | 0.001824 |

Один запуск, мс: среднее 2267.495542, min–max 1299.837459–4152.197000, σ 1332.845365.

Один запуск, USD: среднее 0.000608, min–max 0.000608–0.000608, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
