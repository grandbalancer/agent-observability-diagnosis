# Диагностика сбоя агента

- Разбор `3e01472098584b6ca11ca3aae4cdd8a7`
- Трейс `412100e44efc4d36a811a831508f5290`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_055`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_055 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_055` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S43.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `b8d42b68e2eb84d93d10e93674738aec38521bfd982d9d23f84448fb5666e6d4`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_055` — `/source_manifest/doc_055` (SHA-256 `be875b3a58b65f65358b7448562a22c6a524d1b4a4f281d2b9376dcd4e4a93ca`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `9a135d2bd0141b55e45e664c5570733b57ce8865ea2c0b797c1498cdd410684b`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `62b401af9d6851e27fae480df9d4f15ed2ad7707363b22f8f67c4ee380d60bb5`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `aebd9efcd9e7fc05db9449e8c3f5b3f4621ffe392495896ab353a542b5baab22`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `235dcc17ff04a09cda31f01a2b9fbdd39b45189985b89fb5cf3f140d864a9899`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `06f8b650f300b3e9614c0fda655ff19e9ec1613b5b7d8225a8fef578be880aa5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `5d759489bd35316994f3145b6280bf2df587ba347586a0e40ec9db3a04797eee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 9303.54 | 0.008178 |
| 2 | retrieval / search_documents.rank / probable | 9037.63 | 0.008748 |
| 3 | retrieval / search_documents.rank / probable | 6712.40 | 0.008318 |
| Консенсус | retrieval / search_documents.rank / probable | 25053.57 | 0.025244 |

Один запуск, мс: среднее 8351.189375, min–max 6712.399500–9303.542583, σ 1163.873444.

Один запуск, USD: среднее 0.008415, min–max 0.008178–0.008748, σ 0.000243.

[Журнал повторов](../../../predictions.jsonl)
