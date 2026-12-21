# Диагностика сбоя агента

- Разбор `ce2b49f9afa54c6db7db4c80a060e93e`
- Трейс `42f62e9e30de4621b67ae0cbba4671ec`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'source_type': 'file'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. doc_074 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_075 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_076 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_077 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_078 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.input`, `search_documents.output.results`, `source:doc_074`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_075`, `source:doc_076`, `source:doc_077`, `source:doc_078`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `ce2b49f9afa54c6db7db4c80a060e93e`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S50.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `e2945b9ba1ca8bbe1057f43d64b81d22ff8970212f90c6a5415cdd7fbe9d9e7b`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `a4c75bf147a3df0a5696b8403b9daaac85aaf72585c35b1249f9b3bfe5a8f4ba`)
- `source:doc_074` — `/source_manifest/doc_074` (SHA-256 `7819e61c91f356e4d66d6048028c839070b2cf902c7fa9fd62a313db54535bf0`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `35baca198f6041c72b7fc052c98f0d466e6cdb62d0eab62d90a6c223e8f460d2`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_075` — `/source_manifest/doc_075` (SHA-256 `30ac10d4d5100a50edea5fc1d36676fdbe10e9bae37c58d6a6183befd3dd7440`)
- `source:doc_076` — `/source_manifest/doc_076` (SHA-256 `da9a9eae2328237d35b635e47c1fb95c826c8f90cfed78b688b04da3029148f3`)
- `source:doc_077` — `/source_manifest/doc_077` (SHA-256 `2ccfde36636504bac5a0f917fa8f8dd255a3d6377c0503cdf9fd4c7de5368389`)
- `source:doc_078` — `/source_manifest/doc_078` (SHA-256 `340ad8faa8d97799c501ad7df520efd1198c71d37221ad98119b969781533db5`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `651af45c7c9201a29c3ac50e60f0dba3e1a42d89e01c6face06c64a2104100a9`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `990e365e0d68582919bfbb7e5c22a1e36b2ca520a6a026c9ca7681b43421e632`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4f0b0120a09ebb554def9483af052811e2dc46dbe421bb3edb51706b470bc24c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `72c77f9132b58416165a0bad2f666d7fb0da6df5d501732b64ce318d2ac16b10`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `1285451ff3c90b155fdc324d2fe6547e1d1d34bc0c309bf3f89c2689fdfe082a`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `11c50e149d0a3f1256be9094a4f4387d48d95777e1a5c9dfb6f9a5d647a40a3c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1568.73 | 0.000602 |
| 2 | tool / search_documents / confirmed | 1603.73 | 0.000602 |
| 3 | tool / search_documents / confirmed | 2320.76 | 0.000602 |
| Консенсус | tool / search_documents / confirmed | 5493.22 | 0.001806 |

Один запуск, мс: среднее 1831.074972, min–max 1568.732167–2320.759541, σ 346.553989.

Один запуск, USD: среднее 0.000602, min–max 0.000602–0.000602, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
