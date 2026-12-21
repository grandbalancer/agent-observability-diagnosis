# Диагностика сбоя агента

- Разбор `878c29d389cb47e582f7c0f2ef21dd07`
- Трейс `46ebce65f682433684f4206c9e049727`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_018`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_018` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `гладкая`, `рядом`, `своим`, `совпадает`, `тейлор`, `функция`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_018` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_018', 'doc_065']` (count=2).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S03.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `27ad60c4b851434a702fb7f4a9bc8488059c5107376fe67fc94a3ce3b280d0d8`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_018` из `/source_manifest/doc_018` (SHA-256 `306f1bff6676f3a0127264bbf66d82c61ca246a30f297effb7bdb870e56c926a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a7f63060ee5104c247cff39176bce104ccf82ff0b87e273b43f51e83f1cae9bc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3c962ea3a85e3837e71d5dc031968405c31d566c879680f3081c9aef6628bdad`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ea49e150a58d049d45619ab2c5d72c0730586447d0685645b83d0cfbc88d7f27`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7f077aadaecaf2c623ee2ad5b090e570a7e71ce1c487ebf2c167af92df101e93`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `e60a71b4875fcd0e2298fdacf6321607a73f4475d9019a298d77ccaa9484e9c0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `55cff198696478083f661ca1897d22d6a13b69b0f4e441583f8cd3fcb7b42422`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 10340.53 | 0.010810 |
| 2 | retrieval / search_documents.rank / probable | 11013.63 | 0.011780 |
| 3 | retrieval / search_documents.rank / probable | 8277.45 | 0.010450 |
| Консенсус | retrieval / search_documents.rank / probable | 29631.61 | 0.033040 |

Один запуск, мс: среднее 9877.203764, min–max 8277.450042–11013.629708, σ 1164.094573.

Один запуск, USD: среднее 0.011013, min–max 0.010450–0.011780, σ 0.000562.

[Журнал повторов](../../../predictions.jsonl)
