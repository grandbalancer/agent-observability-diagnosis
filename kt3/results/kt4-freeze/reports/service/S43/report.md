# Диагностика сбоя агента

- Разбор `635ef6a4fde94e57b24d06b09e2a98c3`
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

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_055', 'doc_075', 'doc_029', 'doc_039', 'doc_030']` (count=5).

Точные подстановки — в журнале, analysis_id `635ef6a4fde94e57b24d06b09e2a98c3`, поле `replay[].overrides`.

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
| 1 | retrieval / search_documents.rank / probable | 8945.30 | 0.008358 |
| 2 | retrieval / search_documents.rank / probable | 7212.70 | 0.008438 |
| 3 | retrieval / search_documents.rank / probable | 3924.36 | 0.008148 |
| Консенсус | retrieval / search_documents.rank / probable | 20082.36 | 0.024944 |

Один запуск, мс: среднее 6694.119778, min–max 3924.358042–8945.303208, σ 2082.332856.

Один запуск, USD: среднее 0.008315, min–max 0.008148–0.008438, σ 0.000122.

[Журнал повторов](../../../predictions.jsonl)
