# Диагностика сбоя агента

- Разбор `d3ba861a6775482e9a07607400ceebd8`
- Трейс `f2ff1df2066446a09f080f7088e8fffc`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_012`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_012 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_012`, `index:doc_012`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.009 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_012']` (count=1).

Точные подстановки — в журнале, analysis_id `d3ba861a6775482e9a07607400ceebd8`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S05.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_012` — `/source_manifest/doc_012` (SHA-256 `89e78658ec41afcc0768f6bbc051e69918aef70d7138fdf024a3ab1b87c556b1`)
- `index:doc_012` — `/index_snapshot/doc_012` (SHA-256 `f66f6a06b2e261197e01772692fd4146d7c75e449401545a6f20015d12eebaa0`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `51ecb26c9c3f329cb228a77937a17a7e6670d84c676ff8d52d5a6ae87903ad53`)
- `request.complaint` — `/request/complaint` (SHA-256 `a000e2cd20ffd6eb158cae421fdffdb14fb20451fee32c0dd39b04f0cf771f7a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `bc52e49846c743357dc5081a9e315d0df6796dc1a9eff75ffdaea0abcbd70ce6`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `496f0c6d618ea29f174628e0ca5f28cf044a34f3a763da145ea5487fa1032c3c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1508.88 | 0.000606 |
| 2 | retrieval / search_documents.rank / confirmed | 1742.03 | 0.000606 |
| 3 | retrieval / search_documents.rank / confirmed | 1767.15 | 0.000606 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5018.06 | 0.001818 |

Один запуск, мс: среднее 1672.687236, min–max 1508.878250–1767.154833, σ 116.283761.

Один запуск, USD: среднее 0.000606, min–max 0.000606–0.000606, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
