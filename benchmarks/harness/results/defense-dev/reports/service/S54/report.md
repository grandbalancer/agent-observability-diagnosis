# Диагностика сбоя агента

- Разбор `0eac6933360c4fbcb1fa10fd22149037`
- Трейс `f3ece186156442248c01eb57312a1907`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `insufficient_data`

Не хватает `index_snapshot`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_068` в источнике есть, в индексе не проверено, в выдаче ранжирования нет. Слова после нормализации `predicates`, `visual`. `source:doc_068`, `source:doc_068.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S54.json)

- `source:doc_068` из `/source_manifest/doc_068` (SHA-256 `dcb71015239d6259bdac0ea40b65c3e1d8efbfb5a92dfce9af38a03d5e86a82e`)
- `source:doc_068.query_hits` из `/source_manifest/doc_068/query_hits` (SHA-256 `ad9bdea06919bbf44f705c9b771788ed7483c81773544886b852dbcace38c00d`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `63e06f1857655e4dd0e2fd98f9eb2a5c94ec185fac5c81f1098e6857c58e7547`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e2deaaf49e12f16227586bfa9f20ce7175fc1794709b32fe1e3565f0dbb86675`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8fd62b2b88176fee775962cb14e997ed6f7eb62e2e99db4fc5bb950dfd146a35`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1073.40 | 0.000564 |
| 2 | retrieval / search_documents.rank / probable | 1561.61 | 0.000794 |
| 3 | retrieval / search_documents.rank / probable | 1073.62 | 0.000564 |
| Консенсус | retrieval / search_documents.rank / probable | 3708.63 | 0.001922 |

Один запуск, мс: среднее 1236.209194, min–max 1073.396208–1561.607208, σ 230.091161.

Один запуск, USD: среднее 0.000641, min–max 0.000564–0.000794, σ 0.000108.

[Журнал повторов](../../../predictions.jsonl)
