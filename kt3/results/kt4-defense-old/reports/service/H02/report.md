# Диагностика сбоя агента

- Разбор `5e5cb0e7e5d949f9b90a356c0b9f2e1c`
- Трейс `3581d2b79a5a4f209f6cc2db46c5b11a`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_015` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `игра`, `там`. `source:doc_015`, `source:doc_015.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H02.json)

- `source:doc_015` из `/source_manifest/doc_015` (SHA-256 `cfa8fabc938c4896d39b69fd39782ca57b40b2911a7d016b109946d111ed4a8d`)
- `source:doc_015.query_hits` из `/source_manifest/doc_015/query_hits` (SHA-256 `6941f4bac4bcfb70bac5c2d5a4d933bb3403b38aec263595db725e8d53f9b66b`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `632ac4c118b487b3f5859dc0810672a6dc263ecf29860e1af4acb0ae9be24c10`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d3cb6f3485428864c77d6a7f1cb09ed5f07dca331738a456f2db7b77e591673b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `09c172e8fa63cd13cfd7f3d1e6fb988f087f00244090e0b99651deb5fc9580e5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1832.15 | 0.000736 |
| 2 | retrieval / search_documents.rank / probable | 1644.95 | 0.000576 |
| 3 | retrieval / search_documents.rank / probable | 1639.98 | 0.000576 |
| Консенсус | retrieval / search_documents.rank / probable | 5117.08 | 0.001888 |

Один запуск, мс: среднее 1705.692347, min–max 1639.975292–1832.150250, σ 89.442315.

Один запуск, USD: среднее 0.000629, min–max 0.000576–0.000736, σ 0.000075.

[Журнал повторов](../../../predictions.jsonl)
