# Диагностика сбоя агента

- Разбор `7fde198b75d84b6f9fad5235a3240148`
- Трейс `c49796d382ca4982aaa4e84642092f32`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_013`, `doc_014`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_014` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `005`, `statistics`, `student`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_014` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q39.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `5e630e485f7ee95797603866a8f0dd13383aa87f07832aec84c5939712d662ea`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_014` из `/source_manifest/doc_014` (SHA-256 `f3c666f4f9d6efa1a92c72931875593b836b70edd819a4259eec61dc331f20a6`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e5b6a85d22a1b6bb5e9037e92499be37d13e3640bf202edddc4012b8f9e6bf2c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6c83513ca3f1f60056552a78dccf18618db2de1a074b436e6435fa7c3ae9e46b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4ccc292cd8e882205653019e0c9c934e613aee6fbddf336aef9fead22d36c868`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `839a3b801aad03c0c85e4d73afa6036ecf3d19dd011e85a75636d9430846fd2c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `fdd8f137683970d1982148010f25d23682c594897799d17062bfbd0f0871f1af`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4909.07 | 0.008858 |
| 2 | retrieval / search_documents.rank / probable | 5111.61 | 0.008888 |
| 3 | none / — / probable | 4250.44 | 0.008504 |
| Консенсус | retrieval / search_documents.rank / probable | 14271.12 | 0.026250 |

Один запуск, мс: среднее 4757.039236, min–max 4250.436542–5111.611417, σ 367.641582.

Один запуск, USD: среднее 0.008750, min–max 0.008504–0.008888, σ 0.000174.

[Журнал повторов](../../../predictions.jsonl)
