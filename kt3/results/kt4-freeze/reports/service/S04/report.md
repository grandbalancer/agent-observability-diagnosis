# Диагностика сбоя агента

- Разбор `a5096ae90c9c487995b97967f3588674`
- Трейс `abaa58927216477e9239b4a6a97a391e`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_009 (источник: есть, снимок: нет, выдача ранжирования: нет). doc_010 (источник: есть, снимок: нет, выдача ранжирования: нет). doc_011 (источник: есть, снимок: нет, выдача ранжирования: нет). doc_012 (источник: есть, снимок: нет, выдача ранжирования: нет). doc_013 (источник: есть, снимок: нет, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_009`, `index:doc_009`, `source:doc_010`, `index:doc_010`, `source:doc_011`, `index:doc_011`, `source:doc_012`, `index:doc_012`, `source:doc_013`, `index:doc_013`, `index:idx-2026-10-22`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_009', 'doc_010', 'doc_011', 'doc_012', 'doc_013']` (count=74).

Точные подстановки — в журнале, analysis_id `a5096ae90c9c487995b97967f3588674`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S04.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_009` — `/source_manifest/doc_009` (SHA-256 `b133f53a3bc607c96332d559af059ba4bfbd3518562426e8f11c883edadf3665`)
- `index:doc_009` — `/lookups/index_presence/doc_009` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `source:doc_010` — `/source_manifest/doc_010` (SHA-256 `0b89478fb42cccf2790b380118205540a43504d0c4697cd13503ef46568a4d76`)
- `index:doc_010` — `/lookups/index_presence/doc_010` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `source:doc_011` — `/source_manifest/doc_011` (SHA-256 `3a630c0cab68dd98b85e9e7e637f1453abe8324fbebfff055777086fad01cafd`)
- `index:doc_011` — `/lookups/index_presence/doc_011` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `source:doc_012` — `/source_manifest/doc_012` (SHA-256 `89e78658ec41afcc0768f6bbc051e69918aef70d7138fdf024a3ab1b87c556b1`)
- `index:doc_012` — `/lookups/index_presence/doc_012` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `source:doc_013` — `/source_manifest/doc_013` (SHA-256 `3497c5a6be3d7bd8c9cacc1b02c14040de658b33a6f2f943226d9f1f47d86762`)
- `index:doc_013` — `/lookups/index_presence/doc_013` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `index:idx-2026-10-22` — `/index_snapshot` (SHA-256 `82e206a3b5b1543839aca07c1665886c2c5ff443ab05dc89f7cfbf4a1c2f12c1`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `570c07713ffda03fd7a83fc54cc04538c01549ddee91db87d2b247160a12d519`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `fd139c37b3d561a514c3c831b67bc9a517755132a4ac2d32b450d78c82f70936`)
- `request.complaint` — `/request/complaint` (SHA-256 `d4caec26b887172c5d37020023ec09d0301334558caa511d02e9c7ae40618295`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c370376d79c9d89335596216b9705f5a3797fd8209f9f1047957a3adfc9027be`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `61482fd17d9876f5a287a79f3d5138df0a398b7fa7fea4476f741a0772d4ec3b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1227.10 | 0.000612 |
| 2 | retrieval / search_documents.rank / confirmed | 1681.66 | 0.000612 |
| 3 | retrieval / search_documents.rank / confirmed | 1409.79 | 0.000612 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4318.54 | 0.001836 |

Один запуск, мс: среднее 1439.512750, min–max 1227.095958–1681.655458, σ 186.759752.

Один запуск, USD: среднее 0.000612, min–max 0.000612–0.000612, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
