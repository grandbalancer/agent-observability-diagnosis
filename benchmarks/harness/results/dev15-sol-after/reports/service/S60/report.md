# Диагностика сбоя агента

- Разбор `60e8613eabf44410a6942b97fd77d891`
- Трейс `2f227005b72d4e7d86f757bd50132cbc`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_074`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора исключил запрошенный документ. doc_074 (источник: есть, снимок: есть, выдача ранжирования: нет). `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `source:doc_074`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output`, `request.complaint`, `trace.metadata.user_id`, `session.query`, `trace.metadata.now` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.006 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Эталон разбора по явным ограничениям запроса: `{}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `60e8613eabf44410a6942b97fd77d891`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S60.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `487a865335b6f2418d4d2f18317c4044ad61732f153c31210a917474f9360ef9`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `511a5f303f1e9ad3e3ffe9d41c29bea4ae64a00fde93720e3d52ef70ad5a8647`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `bb08ef4593206cb88d3efab6295ec3b4152828c3e5d859a74ecdc3cdb5b919e5`)
- `source:doc_074` — `/source_manifest/doc_074` (SHA-256 `7819e61c91f356e4d66d6048028c839070b2cf902c7fa9fd62a313db54535bf0`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `05d80ea3b459562a95ffe155b0eeb8981cbaffd922fe4469c787d3d9388d019e`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `13afa28e8f575cc77e724616126070e8f6c9f7281b2e82e97a1841ce8ba9b37d`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `234d9208cafb179f691532c31a0fcab28cab1b6459963083906f62e8230972d2`)
- `request.complaint` — `/request/complaint` (SHA-256 `8bb78b215eab8a95c3485e61d53ecbde62dda44da2f70ca5f7264e5a57da5a02`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `487a865335b6f2418d4d2f18317c4044ad61732f153c31210a917474f9360ef9`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d1f4c0612a5b5f890a1fa000048e5485f4e16f92863719856c05192846b7d1a8`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f32317fd7fffdc0607f599034c8f8c2696c631850e10ce4ae266b19c59f306e2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 2058.56 | 0.000602 |
| 2 | model / parse_query / confirmed | 1861.53 | 0.000602 |
| 3 | model / parse_query / confirmed | 2380.29 | 0.000602 |
| Консенсус | model / parse_query / confirmed | 6300.38 | 0.001806 |

Один запуск, мс: среднее 2100.125292, min–max 1861.526250–2380.292292, σ 213.815299.

Один запуск, USD: среднее 0.000602, min–max 0.000602–0.000602, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
