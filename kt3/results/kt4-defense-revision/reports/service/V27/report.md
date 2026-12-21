# Диагностика сбоя агента

- Разбор `0739280707b443d4879377052e76b351`
- Трейс `7d3c131ad6bd441aafca268850029970`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Ответ после замены прошёл проверку. В журнале остались ошибки вызовов `search_documents`.

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. Инструмент повторил вызов после ошибки аргументов. База получила другие аргументы, чем поисковый инструмент. `doc_001` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c205d0a60090`, страница 1. `doc_002` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `40a05d7826ac`, страница 1. `doc_003` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `67f297f81c92`, страница 1. `doc_004` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `a1cce3ad9817`, страница 1. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `f9f2d6ff38b0`, страница 1. `search_documents.input`, `search_documents.output.results`, `source:doc_001`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_002`, `source:doc_003`, `source:doc_004`, `source:doc_005`, `search_documents[1].status_message`, `search_documents[2].input`, `search_documents.db.query.input`, `index:uploaded_at` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.010 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V27.json)

- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `8b8cd802cefb3a30de72d791a9b5ad346d427a538e9d1aeed68e9660fbec5568`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5ef750ea9a97de1d7ddf552a493f0ea46c97974c30c798363f0ea964b91efe2f`)
- `source:doc_001` из `/source_manifest/doc_001` (SHA-256 `7d3347b84ffec7495a6683fcdf4e8a6466137c4449aa7d978ed136cf063afddf`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `031ed7050a91e67a3765f2f647928c230688bafc9d801b3c697b422a11f89b7c`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` из `/source_manifest/doc_002` (SHA-256 `5949427608f6e9f64698c0b0d135ef28a05e9829fa10528080da91cc08b1f99a`)
- `source:doc_003` из `/source_manifest/doc_003` (SHA-256 `8a7869cb932f93d6af12ee61be1f8156f600e38e20648c0c374c0bed1ea8bdd1`)
- `source:doc_004` из `/source_manifest/doc_004` (SHA-256 `44e367528e482a72b8ad62ad6ea08911d1b61aaf6f3e269f03c2416264856b95`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `f05692d08edd1b1c3476fef49542e4e0a5268c0a8d8e9f11cacadf44800468bb`)
- `search_documents[1].status_message` из `/trace/spans/search_documents/metadata/attempts/0/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents[2].input` из `/trace/spans/search_documents/metadata/attempts/1/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `index:uploaded_at` из `/lookups/index_dates` (SHA-256 `d27e7a6e17867cc489241cbff588975c41caa04733190516980babbdb0c00ff4`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `61ce6a1f9ea956e054bd42bace4a6326da14532bdcd9815cb66065b5f01159a1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `477a1133fa9e0a3528ae790552df2331d639118b23c9234c5d72600f3a76c450`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c81d7e8c453b7bfa725ee591a9a2543c6a46cc1d66d951d1369f79fa1df3989d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `51068067782ce91d6dac8f8ca503bf0ffb55b71375af5bd08e7f8328a1560ebf`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2126.04 | 0.001006 |
| 2 | tool / search_documents / confirmed | 1549.06 | 0.000836 |
| 3 | tool / search_documents / confirmed | 1664.91 | 0.000876 |
| Консенсус | tool / search_documents / confirmed | 5340.01 | 0.002718 |

Один запуск, мс: среднее 1780.001667, min–max 1549.061167–2126.037750, σ 249.213081.

Один запуск, USD: среднее 0.000906, min–max 0.000836–0.001006, σ 0.000073.

[Журнал повторов](../../../predictions.jsonl)
