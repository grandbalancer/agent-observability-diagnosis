# Диагностика сбоя агента

- Разбор `f721e30b78f04d4da244473a2e009be3`
- Трейс `5c7a16a882504f91a4d35cd943063d86`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_075` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `blast`, `eldritch`, `hand`, `mage`. `source:doc_075`, `source:doc_075.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V44.json)

- `source:doc_075` из `/source_manifest/doc_075` (SHA-256 `3b69077bf4730cca3ea9940ccad1847888c69ea48950acdd7140975ee1d10a3d`)
- `source:doc_075.query_hits` из `/source_manifest/doc_075/query_hits` (SHA-256 `4972040b7629477afa85f5b2943245d09c7398c40fd10b58a46b5900f53d3374`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `d60d0a0771eae10e038ec991beaf861fce9a3ca913026387a0e91fe4584e1aed`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c3cdffa5004360e124ef2c0ace4fea2b608059489ca6a9f58942cbc18fb5c104`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f6421090db9f888982e2f47801f3a3e5e9d1264306ca9bb342f5590e4b059874`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1275.66 | 0.000574 |
| 2 | retrieval / search_documents.rank / probable | 1400.65 | 0.000724 |
| 3 | retrieval / search_documents.rank / probable | 1114.98 | 0.000574 |
| Консенсус | retrieval / search_documents.rank / probable | 3791.29 | 0.001872 |

Один запуск, мс: среднее 1263.764625, min–max 1114.976666–1400.654125, σ 116.930414.

Один запуск, USD: среднее 0.000624, min–max 0.000574–0.000724, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
