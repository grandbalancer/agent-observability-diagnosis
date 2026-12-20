# Диагностика сбоя агента

- Разбор `841e8089574f480887cf0205532574a4`
- Трейс `3b84fed8eca74cbdaef7486694965c14`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_076`; фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_076 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_076`, `index:doc_076`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_076']` (count=1).

Точные подстановки — в журнале, analysis_id `841e8089574f480887cf0205532574a4`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S66.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_076` — `/source_manifest/doc_076` (SHA-256 `da9a9eae2328237d35b635e47c1fb95c826c8f90cfed78b688b04da3029148f3`)
- `index:doc_076` — `/index_snapshot/doc_076` (SHA-256 `802fd8d283182e6bc8b196a0f474c335545b14931adb8defaa423ace78a75eab`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `1238fe60a57d3e2f0f319b33cdf3b1476895901e1fdfcb20ebdeceb5610206e5`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `c9094f8ab2aa71520b22d6e7c3854d022369624721af6d98aae0f19e7399e7f6`)
- `request.complaint` — `/request/complaint` (SHA-256 `b444f8403bde68701ba70880571493d8ebe65824c5679977effc6eba817e1ab5`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5650f78173f51c7e3eba550ccdeaac33df30bf364dc2099fd70672d4cf26117c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 2115.32 | 0.000598 |
| 2 | retrieval / search_documents.rank / confirmed | 2445.16 | 0.000598 |
| 3 | retrieval / search_documents.rank / confirmed | 2065.30 | 0.000598 |
| Консенсус | retrieval / search_documents.rank / confirmed | 6625.78 | 0.001794 |

Один запуск, мс: среднее 2208.591806, min–max 2065.296792–2445.156750, σ 168.518756.

Один запуск, USD: среднее 0.000598, min–max 0.000598–0.000598, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
