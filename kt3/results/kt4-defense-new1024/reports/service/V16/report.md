# Диагностика сбоя агента

- Разбор `417d6796659540eab14603f5dc484150`
- Трейс `a94ddefbfb6347dda17146da3e3e445e`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_008`, `doc_007`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_007` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_007` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_007', 'doc_008']` (count=2).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V16.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `e10068a866daa23b03604829e991960a84d890d08e3e5be1d9d8f49683bb0201`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_007` из `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5e4f827ef0341c077780f4e552c1a019c6eaf174c1efdc6a7c03373ca35dd1ad`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4a556178fb059b826fcf00bf66264d8fa952350888120c0ca421c901f6999aa9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `97a1eebf9c4ba88311b049e4f4b538aa9f3c75981f34de5f2d5d0b75158f9f41`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `05f29d6da664a07d892a400198254623b4d43a25cd42e5dc14ca8dbfe0c57af5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `de09bcc2d19b46c2296e21f94f740a4ee06689338c739d920404bcea8603ce87`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4fcfede0543233d5798c4298d8fab04e6fa3542aca269f336b55a23c2ae2453c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 5675.85 | 0.008952 |
| 2 | retrieval / search_documents.rank / probable | 3628.11 | 0.008142 |
| 3 | retrieval / search_documents.rank / probable | 6883.30 | 0.009602 |
| Консенсус | retrieval / search_documents.rank / probable | 16187.26 | 0.026696 |

Один запуск, мс: среднее 5395.754903, min–max 3628.113500–6883.303625, σ 1343.603270.

Один запуск, USD: среднее 0.008899, min–max 0.008142–0.009602, σ 0.000597.

[Журнал повторов](../../../predictions.jsonl)
