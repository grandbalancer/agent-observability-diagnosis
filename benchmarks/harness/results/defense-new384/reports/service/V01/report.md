# Диагностика сбоя агента

- Разбор `41c06cd6d2f648d886f98ed68c2b16a6`
- Трейс `b82698abaa1b4b0194182a848ab86995`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Индекс пометил подходящий по словам запроса файл как копию другого документа. `doc_067` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `episode`, `episodes`, `idx`, `record`, `sim`. В индексе файл отмечен как копия `doc_073`. `source:doc_067`, `index:doc_067.duplicate_of`, `source:doc_067.query_hits`, `index:doc_067`, `search_documents.rank.output.doc_ids`, `trace.metadata.user_id`, `session.query` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V01.json)

- `source:doc_067` из `/source_manifest/doc_067` (SHA-256 `96db4fea1dc73a960b0dc564fad3cfbecccb35a8e71ea81754ebf534eb6737d1`)
- `index:doc_067.duplicate_of` из `/index_snapshot/doc_067/duplicate_of` (SHA-256 `96adb9b9fc96e9e180ec1d54bbde7f2839381b79bbaa87beeeec825e0e6e9a65`)
- `source:doc_067.query_hits` из `/source_manifest/doc_067/query_hits` (SHA-256 `ecb9d8997ed28311a603dad4530a4f47b76d396f04b94f3f57623311af12a268`)
- `index:doc_067` из `/index_snapshot/doc_067` (SHA-256 `93f608874674c42dc896f688b67714d241d10108cf0532be3ed4f5a25fc3b6e2`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `38bfd20809f49d2ed534ad2cc825f3458b3d4f39346a031d873ec2bd38422459`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `8bd9dba792821e018a989fc9fa3dc915c38e4c45f97d74df58ab3afe47af01d8`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a870e144a40664ae13845aea5073a5ad1c6e292ed3bdab6d6fc2201ff7b6422f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c82160eba91d0106eded51bec891e12091807de43e9c658a7936d14bd7c9462d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `22b9b2b3229a90cf6578050fd7b74e74f4dc7bc08025f5addc508ed0e45ef445`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `33282aeb66da25e9e7ac4abd97e09a4dd6c6a68e47237bc5869e95f3d7e72782`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `46c85074475586fe75137e88be05e7229eb1132d40da178650da6e9e5e0c0566`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3450b0812875178b5e67f67d0b1bdb14d69e620cbf0885672aff60f8ba0de9ae`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 2371.19 | 0.001000 |
| 2 | retrieval / search_documents.rank / probable | 2447.82 | 0.000950 |
| 3 | retrieval / search_documents.rank / probable | 2693.76 | 0.001080 |
| Консенсус | retrieval / search_documents.rank / probable | 7512.77 | 0.003030 |

Один запуск, мс: среднее 2504.258139, min–max 2371.187250–2693.762291, σ 137.603777.

Один запуск, USD: среднее 0.001010, min–max 0.000950–0.001080, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
