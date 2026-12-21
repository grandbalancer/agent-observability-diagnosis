# Диагностика сбоя агента

- Разбор `2e4da691174748a28f12780a537f6d00`
- Трейс `93c0a3956f1e4569bb2e89e45b3ea83b`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_006`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. doc_006 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.output.results[doc_006].source`, `source:doc_006`, `source:doc_006.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.006 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `2e4da691174748a28f12780a537f6d00`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S62.json)

- `search_documents.output.results[doc_006].source` — `/trace/spans/search_documents/output/results/0/source` (SHA-256 `6c2046c458eb551e905518624748537773c3ed48c3e34ac3bf5585637736bfdd`)
- `source:doc_006` — `/source_manifest/doc_006` (SHA-256 `e2d181432470d73087d25f393c10bed3ac9ecc8a990edd1fca9de9d813bc6a3f`)
- `source:doc_006.path` — `/source_manifest/doc_006/path` (SHA-256 `b13310f017b5459f67476101352197fb1252c557d8634ea2546dc5f6d52e2cd7`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `d1b09891f4d51619dbe61403c7d457ff9534257cf32ddbb14317034a0bfc6370`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ddb698590f405788bdfc91153d778d48be7529b63d64b15f1b6005e4de6638`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `3d4f7b5861766c1ed9d6e600d5471729cf77555481d7d9682e38b167c9807fa8`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `02d56dac7466939ac1d35aa0d9be77c5a85820b1a0411f3b66a5a3ab7c048c4e`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `20208fee563e39d9ad9bfa1b1d5afded531c3e7a368dadf5c791eecbffae6117`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `532b491a8ea4cd5b6947d9b0567bbfdf59156de68d77d85783abbb61a01ba6e0`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `b746f376566c17459f54c0b8a38e7406186774112497552d3d974cd6ae2866a6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1778.19 | 0.000586 |
| 2 | tool / search_documents / confirmed | 1754.21 | 0.000586 |
| 3 | tool / search_documents / confirmed | 1743.68 | 0.000586 |
| Консенсус | tool / search_documents / confirmed | 5276.07 | 0.001758 |

Один запуск, мс: среднее 1758.691514, min–max 1743.676209–1778.185458, σ 14.439892.

Один запуск, USD: среднее 0.000586, min–max 0.000586–0.000586, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
