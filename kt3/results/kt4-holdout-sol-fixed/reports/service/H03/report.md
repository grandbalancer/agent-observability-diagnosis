# Диагностика сбоя агента

- Разбор `0611aeac908a4475b2181692027b41ac`
- Трейс `c0205d52fb2b40a0a139dd3714940bc2`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_011 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_011`, `index:doc_011`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.022 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_011']` (count=1).

Точные подстановки — в журнале, analysis_id `0611aeac908a4475b2181692027b41ac`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H03.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_011` — `/source_manifest/doc_011` (SHA-256 `3a630c0cab68dd98b85e9e7e637f1453abe8324fbebfff055777086fad01cafd`)
- `index:doc_011` — `/index_snapshot/doc_011` (SHA-256 `0fcb2ffcdb72d5b523779fd3826aae442754ba0d40236789598218b9deacc177`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `54c0a7b3f839579b20fe784c8a1014d747a7398f65c2aa3c8170d1303fd7d806`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `4ed3e7494da906ba4999dc14c87c79d9b480332268bfa676977a6862540ae3c4`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `73f8ca81ae3077af0fc2b429ccfa584ed63e822c3119c34f739e094fbc083d52`)
- `request.complaint` — `/request/complaint` (SHA-256 `554ce39a2b07a773c47db44e02c71d9cb7ea38850742b2716f21274c5c3e70d6`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c59d116f50bcf76699bbabbb7cb6822abd475dfd433623feeb02b9d22c8c673c`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `a5a45e88218f91304491abc4c566ac837ce06dbfeac43f0093c87c10b419333d`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 2108.38 | 0.000600 |
| 2 | retrieval / search_documents.rank / confirmed | 1699.45 | 0.000600 |
| 3 | retrieval / search_documents.rank / confirmed | 1667.04 | 0.000600 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5474.86 | 0.001800 |

Один запуск, мс: среднее 1824.954931, min–max 1667.039750–2108.379917, σ 200.847901.

Один запуск, USD: среднее 0.000600, min–max 0.000600–0.000600, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
