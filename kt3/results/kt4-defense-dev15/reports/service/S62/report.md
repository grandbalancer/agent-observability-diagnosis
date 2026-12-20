# Диагностика сбоя агента

- Разбор `a102f87bf0cf4dcaa7fbbe5b80e7b728`
- Трейс `34a88764612149ed96cb22928b75e7eb`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_006`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_006` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `fc57d7a31a3d`, страница 1. `search_documents.output.results[doc_006].source`, `source:doc_006`, `source:doc_006.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S62.json)

- `search_documents.output.results[doc_006].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `6c2046c458eb551e905518624748537773c3ed48c3e34ac3bf5585637736bfdd`)
- `source:doc_006` из `/source_manifest/doc_006` (SHA-256 `ba4430dbcd589a75363e018dc8d034060225312770a644d8a4f3e341b1c8a3d3`)
- `source:doc_006.path` из `/source_manifest/doc_006/path` (SHA-256 `b13310f017b5459f67476101352197fb1252c557d8634ea2546dc5f6d52e2cd7`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `d1b09891f4d51619dbe61403c7d457ff9534257cf32ddbb14317034a0bfc6370`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ddb698590f405788bdfc91153d778d48be7529b63d64b15f1b6005e4de6638`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3d4f7b5861766c1ed9d6e600d5471729cf77555481d7d9682e38b167c9807fa8`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `02d56dac7466939ac1d35aa0d9be77c5a85820b1a0411f3b66a5a3ab7c048c4e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `20208fee563e39d9ad9bfa1b1d5afded531c3e7a368dadf5c791eecbffae6117`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `532b491a8ea4cd5b6947d9b0567bbfdf59156de68d77d85783abbb61a01ba6e0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `b746f376566c17459f54c0b8a38e7406186774112497552d3d974cd6ae2866a6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2290.61 | 0.001026 |
| 2 | tool / search_documents / confirmed | 1984.65 | 0.000866 |
| 3 | tool / search_documents / confirmed | 2294.77 | 0.001046 |
| Консенсус | tool / search_documents / confirmed | 6570.04 | 0.002938 |

Один запуск, мс: среднее 2190.013625, min–max 1984.653834–2294.774959, σ 145.221246.

Один запуск, USD: среднее 0.000979, min–max 0.000866–0.001046, σ 0.000081.

[Журнал повторов](../../../predictions.jsonl)
