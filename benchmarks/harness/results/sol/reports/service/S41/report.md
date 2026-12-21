# Диагностика сбоя агента

- Разбор `9922b27df2e14f95aa2d47acabbfd1b5`
- Трейс `b3cc819509e64ee5abb06501a0475010`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_005 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_006 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_007 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_008 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_005`, `index:doc_005`, `source:doc_006`, `index:doc_006`, `source:doc_007`, `index:doc_007`, `source:doc_008`, `index:doc_008`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_005', 'doc_006', 'doc_007', 'doc_008']` (count=4).

Точные подстановки — в журнале, analysis_id `9922b27df2e14f95aa2d47acabbfd1b5`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S41.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_005` — `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `index:doc_005` — `/index_snapshot/doc_005` (SHA-256 `453d9fe1169b1b61a67f4805eecbcbe57707c1fa9af6e17f5063e96423727409`)
- `source:doc_006` — `/source_manifest/doc_006` (SHA-256 `e2d181432470d73087d25f393c10bed3ac9ecc8a990edd1fca9de9d813bc6a3f`)
- `index:doc_006` — `/index_snapshot/doc_006` (SHA-256 `1751c1f4ccbd02b59a9df3a2a29b661e6865ef7158992e6f20bad9b8f232d4eb`)
- `source:doc_007` — `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `index:doc_007` — `/index_snapshot/doc_007` (SHA-256 `7199352bf23f4bc0562b9165a4b349b405016f2e3f754c96006914f49fd1d5f0`)
- `source:doc_008` — `/source_manifest/doc_008` (SHA-256 `bda28b62b6377f18c2a93b71a9b2558f5bdaa109d67ac2970e0395f44f2f7750`)
- `index:doc_008` — `/index_snapshot/doc_008` (SHA-256 `c21b5933f321478ef0f06ae859470597168931df544a9a707149271ccf62ae11`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `b3d9d83cbb03643f08f857bd7cc22ae421abb6a79bf2050b70f3a951e92fda9b`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `d92ed77794a9fe5472a49742625aac4114f00d2be81bc8c3fd85508282d451ce`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `33490fa213e4da76c6e083e8e1ab2f28a28d4ce0e138ecad153ae25889c90251`)
- `request.complaint` — `/request/complaint` (SHA-256 `25f092ce2c10b92be97ca1cc115983d57f1de37369796d7a86b619891240419a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a56aeb84908525256c9c497691508f01ed041f9750301d33886bb83ee2a70c75`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `44e8dd5273b2641aa7bd28237d87254ac9404ac7c21ad749e05eaa1215ca7772`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1660.55 | 0.000614 |
| 2 | retrieval / search_documents.rank / confirmed | 1282.32 | 0.000614 |
| 3 | retrieval / search_documents.rank / confirmed | 1317.17 | 0.000614 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4260.05 | 0.001842 |

Один запуск, мс: среднее 1420.015097, min–max 1282.322916–1660.547708, σ 170.676329.

Один запуск, USD: среднее 0.000614, min–max 0.000614–0.000614, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
