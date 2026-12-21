# Диагностика сбоя агента

- Разбор `7e7538c0d4634c049e23f3153b930075`
- Трейс `08aeb54daa9048faa88c32cf3e6cf377`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_067`, `doc_064`, `doc_068`, `doc_063`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_063 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_064 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_067 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_068 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_067`, `source:doc_064`, `source:doc_068`, `source:doc_063` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.020 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_063', 'doc_064', 'doc_067', 'doc_068', 'doc_016']` (count=9).

Точные подстановки — в журнале, analysis_id `7e7538c0d4634c049e23f3153b930075`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H23.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `ddebb91a4cd26658828e45fab7a0283541c3222c9d8da0cd0fba8831b8a64ea0`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_067` — `/source_manifest/doc_067` (SHA-256 `66a2b5fc1c7a44c6d15a0a3c25a1e8f4db4417f2868c5cd55eaef3404cd9efb2`)
- `source:doc_064` — `/source_manifest/doc_064` (SHA-256 `153646f41b4b82f490851f4ca48a105eeedbe24b59d7f2ed464f9f656208c679`)
- `source:doc_068` — `/source_manifest/doc_068` (SHA-256 `a6589571c6c40bac1151ad178172bd4105f0229216917dedc0cbf2add8a7447b`)
- `source:doc_063` — `/source_manifest/doc_063` (SHA-256 `4bc82be63fff3681a3106cfbd369a0e5319fe9a9d3981b9f7935094e21770e88`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `ff4734af9c26a45e810742631e3763848204cb794827ce5ef127fc42dec2eece`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `559cf91cddd7b26a77397adc0fe32828255f02c5387d401a168a2e8872555f8b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `b397984470103eb0c697b6e2a2775e0e25c1872b4cbfc84d0b4a158ad19261a9`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c0da517666dfe978156a72a0e81ee19f5ce8bc846ee3fe04eb6772e65adf9510`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d665dd33526b976f8fe736f6dc8f68bf938056283f3d11d38bc64066455b68b4`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `4ffbee583c26d08cbba3a9827bf0277360a8be982b7d7bc5bc604a00c1197b62`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 9019.04 | 0.008666 |
| 2 | retrieval / search_documents.rank / probable | 8669.76 | 0.008506 |
| 3 | retrieval / search_documents.rank / probable | 8140.71 | 0.008586 |
| Консенсус | retrieval / search_documents.rank / probable | 25829.52 | 0.025758 |

Один запуск, мс: среднее 8609.838597, min–max 8140.710750–9019.041250, σ 361.071912.

Один запуск, USD: среднее 0.008586, min–max 0.008506–0.008666, σ 0.000065.

[Журнал повторов](../../../predictions.jsonl)
