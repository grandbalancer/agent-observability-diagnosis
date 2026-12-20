# Диагностика сбоя агента

- Разбор `418a5e593cdc421482c917c4e534e9bc`
- Трейс `cbdc9e544cdb46eea1144155e69c37c3`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_037` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `кубсат`, `спутники`, `формата`, `эксперимент`. `source:doc_037`, `source:doc_037.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V42.json)

- `source:doc_037` из `/source_manifest/doc_037` (SHA-256 `97555e99bd8c7d18e32c0a21d0549cac8328e0037d549e85f82b32acb01f3c14`)
- `source:doc_037.query_hits` из `/source_manifest/doc_037/query_hits` (SHA-256 `aa105f361394f25be1577a02d78763ca5224a9954a0dcbfdf8107ee6f7162a2b`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `77bf31ad9da80f4f5ffb9531965a31c48e8cf709aa1e898d391f91c81d160e7f`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f568f2e6f7493c4ebce6703d915412ff8fb822ce07a39e58c71e880782cbe2e4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `891023cc4d52d892ed00a92dbea97cdf7d93a3c5c6a25aa4f4f56b1b9a2ffc64`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1484.71 | 0.000760 |
| 2 | retrieval / search_documents.rank / probable | 1480.21 | 0.000750 |
| 3 | retrieval / search_documents.rank / probable | 1371.14 | 0.000570 |
| Консенсус | retrieval / search_documents.rank / probable | 4336.06 | 0.002080 |

Один запуск, мс: среднее 1445.353111, min–max 1371.137375–1484.711916, σ 52.510623.

Один запуск, USD: среднее 0.000693, min–max 0.000570–0.000760, σ 0.000087.

[Журнал повторов](../../../predictions.jsonl)
