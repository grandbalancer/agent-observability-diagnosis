# Диагностика сбоя агента

- Разбор `2b8c60023c3246d7af55b001a61ecb21`
- Трейс `0176471167e3442fba76740e7363e7b0`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_038`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_038` в источнике есть, в индексе нет, в выдаче ранжирования нет. Слова после нормализации `apache`, `arrow`, `dora`, `данными`, `через`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_038` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.010 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_038', 'doc_014']` (count=2).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q44.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `7ad1bb2d71007f1439a436a7d6ab33d9b1698f77b34f81abbd59f5ef0fd0de0c`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_038` из `/source_manifest/doc_038` (SHA-256 `c3cbe30250d3d9c82297ee2977e1fd5dd9139322b1a45954b525853645ff14ac`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `fb22ceee0e058b4de8add6a1684f9aaf337f9c48e83d06c200b39472993c759e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `22458c1f3a63f78c0b956b48287a3eba56256863518d5b2624c80110d7225bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `e766f636195eab0e27212b6ab5beb3a6b7a79d5894b1dce4bcc115b7a371abf3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `8885eb41a2a170afe7567e3e3aa68e4cf6090635d59d2223f0d4ff1bc570d3dd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `56a3a44b534b432404cd44dcf466d1acaa9b76ece7df2bcb3553f4a0e465864a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `633d61462ace36c2a5d453d6f9551a7e6bbe201f4f713b332cd2e52812ae49fd`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4912.06 | 0.008740 |
| 2 | retrieval / search_documents.rank / probable | 5563.46 | 0.008860 |
| 3 | retrieval / search_documents.rank / probable | 4943.27 | 0.008740 |
| Консенсус | retrieval / search_documents.rank / probable | 15418.79 | 0.026340 |

Один запуск, мс: среднее 5139.595736, min–max 4912.055583–5563.460000, σ 299.988106.

Один запуск, USD: среднее 0.008780, min–max 0.008740–0.008860, σ 0.000057.

[Журнал повторов](../../../predictions.jsonl)
