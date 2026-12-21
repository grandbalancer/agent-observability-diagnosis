# Диагностика сбоя агента

- Разбор `e271ce565ef94bf8bf0aede2a8e5f730`
- Трейс `51aaa0c2ba2844a0b76e7916f094ea86`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'file'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. `doc_074` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `fc6fc842ad1c`, страница 1. `doc_075` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `7616bbfa4f98`, страница 1. `doc_076` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c205924de0fe`, страница 1. `doc_077` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c70c64ae62a8`, страница 1. `doc_078` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `e9faf7b714ee`, страница 1. `search_documents.input`, `search_documents.output.results`, `source:doc_074`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_075`, `source:doc_076`, `source:doc_077`, `source:doc_078`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S50.json)

- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `e2945b9ba1ca8bbe1057f43d64b81d22ff8970212f90c6a5415cdd7fbe9d9e7b`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a4c75bf147a3df0a5696b8403b9daaac85aaf72585c35b1249f9b3bfe5a8f4ba`)
- `source:doc_074` из `/source_manifest/doc_074` (SHA-256 `5d28ee51d7f61ad39dd0e090c9aca26c07de043b9b51207bd0cf137491c351b4`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `35baca198f6041c72b7fc052c98f0d466e6cdb62d0eab62d90a6c223e8f460d2`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_075` из `/source_manifest/doc_075` (SHA-256 `d9017e619bfad25b786bfcfe27b95f8d390c5a4887346cdf3a71625a36ff3421`)
- `source:doc_076` из `/source_manifest/doc_076` (SHA-256 `400976cacf37b98eefaef06999e45bb6e672265870acbf340fa1ce443ad0aa77`)
- `source:doc_077` из `/source_manifest/doc_077` (SHA-256 `ffa4b4ef166aee227462c4ab8496c8141a78138a3e7e1f402b31b499ea754340`)
- `source:doc_078` из `/source_manifest/doc_078` (SHA-256 `16d680b82f8adf55ebe0eb9cccedeba72347b5e4b4266762972249e369abd401`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `651af45c7c9201a29c3ac50e60f0dba3e1a42d89e01c6face06c64a2104100a9`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `990e365e0d68582919bfbb7e5c22a1e36b2ca520a6a026c9ca7681b43421e632`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4f0b0120a09ebb554def9483af052811e2dc46dbe421bb3edb51706b470bc24c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `72c77f9132b58416165a0bad2f666d7fb0da6df5d501732b64ce318d2ac16b10`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1285451ff3c90b155fdc324d2fe6547e1d1d34bc0c309bf3f89c2689fdfe082a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `11c50e149d0a3f1256be9094a4f4387d48d95777e1a5c9dfb6f9a5d647a40a3c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 3006.80 | 0.001062 |
| 2 | tool / search_documents / confirmed | 2125.04 | 0.000782 |
| 3 | tool / search_documents / confirmed | 2993.11 | 0.000962 |
| Консенсус | tool / search_documents / confirmed | 8124.95 | 0.002806 |

Один запуск, мс: среднее 2708.315792, min–max 2125.038167–3006.797916, σ 412.477411.

Один запуск, USD: среднее 0.000935, min–max 0.000782–0.001062, σ 0.000116.

[Журнал повторов](../../../predictions.jsonl)
