# Диагностика сбоя агента

- Разбор `5924398a5d554e92b64d0b76efa2b94b`
- Трейс `2417c29ff08148baa877f89cbf12297d`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_017`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_017 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_017` |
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

Эталон ранжирования по источнику и фильтрам: `['doc_017', 'doc_065']` (count=2).

Точные подстановки — в журнале, analysis_id `5924398a5d554e92b64d0b76efa2b94b`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S03.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `27ad60c4b851434a702fb7f4a9bc8488059c5107376fe67fc94a3ce3b280d0d8`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_017` — `/source_manifest/doc_017` (SHA-256 `a7200d32783e0d0cf79874cfa3fc6f0275c300bef79a59f3b098504784c8bb22`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a7f63060ee5104c247cff39176bce104ccf82ff0b87e273b43f51e83f1cae9bc`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `3c962ea3a85e3837e71d5dc031968405c31d566c879680f3081c9aef6628bdad`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `ea49e150a58d049d45619ab2c5d72c0730586447d0685645b83d0cfbc88d7f27`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7f077aadaecaf2c623ee2ad5b090e570a7e71ce1c487ebf2c167af92df101e93`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `e60a71b4875fcd0e2298fdacf6321607a73f4475d9019a298d77ccaa9484e9c0`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `55cff198696478083f661ca1897d22d6a13b69b0f4e441583f8cd3fcb7b42422`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 10534.53 | 0.010012 |
| 2 | retrieval / search_documents.rank / probable | 10092.73 | 0.009052 |
| 3 | retrieval / search_documents.rank / probable | 9645.84 | 0.009582 |
| Консенсус | retrieval / search_documents.rank / probable | 30273.10 | 0.028646 |

Один запуск, мс: среднее 10091.034708, min–max 9645.838375–10534.534875, σ 362.810809.

Один запуск, USD: среднее 0.009549, min–max 0.009052–0.010012, σ 0.000393.

[Журнал повторов](../../../predictions.jsonl)
