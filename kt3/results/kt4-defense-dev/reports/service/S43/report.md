# Диагностика сбоя агента

- Разбор `44b0cab07ea14a29ab49fd98bd146466`
- Трейс `53884d492c704da8ac060a19321ec468`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Индекс пометил подходящий по словам запроса файл как копию другого документа. `doc_067` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `episode`, `record`, `training`. В индексе файл отмечен как копия `doc_073`. `source:doc_067`, `index:doc_067.duplicate_of`, `source:doc_067.query_hits`, `index:doc_067`, `search_documents.rank.output.doc_ids`, `trace.metadata.user_id`, `session.query` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S43.json)

- `source:doc_067` из `/source_manifest/doc_067` (SHA-256 `cfd5ce66dd5693ac3fcd7dd5bd5ab1339b5abef052715f887c732861ba01de07`)
- `index:doc_067.duplicate_of` из `/index_snapshot/doc_067/duplicate_of` (SHA-256 `96adb9b9fc96e9e180ec1d54bbde7f2839381b79bbaa87beeeec825e0e6e9a65`)
- `source:doc_067.query_hits` из `/source_manifest/doc_067/query_hits` (SHA-256 `ffae1cdf0d2d97ad6928927690dfa8a89d6be274f05c5971cbc9fe30b2087ccb`)
- `index:doc_067` из `/index_snapshot/doc_067` (SHA-256 `93f608874674c42dc896f688b67714d241d10108cf0532be3ed4f5a25fc3b6e2`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `b8d42b68e2eb84d93d10e93674738aec38521bfd982d9d23f84448fb5666e6d4`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `f9f2e5d0f88aedbefc51779967122e459cafbe92e8b9a4ae892045cd3994db24`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9a135d2bd0141b55e45e664c5570733b57ce8865ea2c0b797c1498cdd410684b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `62b401af9d6851e27fae480df9d4f15ed2ad7707363b22f8f67c4ee380d60bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `aebd9efcd9e7fc05db9449e8c3f5b3f4621ffe392495896ab353a542b5baab22`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `235dcc17ff04a09cda31f01a2b9fbdd39b45189985b89fb5cf3f140d864a9899`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `06f8b650f300b3e9614c0fda655ff19e9ec1613b5b7d8225a8fef578be880aa5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `5d759489bd35316994f3145b6280bf2df587ba347586a0e40ec9db3a04797eee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 2733.96 | 0.000974 |
| 2 | retrieval / search_documents.rank / probable | 1285.41 | 0.000584 |
| 3 | retrieval / search_documents.rank / probable | 1733.73 | 0.000764 |
| Консенсус | retrieval / search_documents.rank / probable | 5753.10 | 0.002322 |

Один запуск, мс: среднее 1917.701236, min–max 1285.412833–2733.957042, σ 605.504245.

Один запуск, USD: среднее 0.000774, min–max 0.000584–0.000974, σ 0.000159.

[Журнал повторов](../../../predictions.jsonl)
