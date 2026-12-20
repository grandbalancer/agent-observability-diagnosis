# Диагностика сбоя агента

- Разбор `b350ab856d554b9d8f1911955e4f4447`
- Трейс `00b9fd4fba7c4b44832174f5a74ef6a9`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `insufficient_data`

Не хватает `git_sha`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_001` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `пирог`, `рецепт`, `яблоко`. `source:doc_001`, `source:doc_001.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S37.json)

- `source:doc_001` из `/source_manifest/doc_001` (SHA-256 `4c00f9700f42936e40e1f2c5a5d06ce3cc9bca7b83005ecd6d5fbdfdc7aee7a9`)
- `source:doc_001.query_hits` из `/source_manifest/doc_001/query_hits` (SHA-256 `4ec68f38da65ce53e8334e22ae89b8c1661ac009df9e856d86844d3c06a4873f`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `00b4da553ca0c109f24addc7b0bb458d0e9cb71c0781a0b1244d295191360d87`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `945a5cb7c0c0a84a2a1db1ee6a88ea27a0972b86803105b1b0ce13e5e84b2259`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1cf25a9824b73cff6c326994b118faef6cbc40dd6910f9778e494a1289c0afea`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 2079.91 | 0.000864 |
| 2 | retrieval / search_documents.rank / probable | 1231.68 | 0.000574 |
| 3 | retrieval / search_documents.rank / probable | 1227.92 | 0.000574 |
| Консенсус | retrieval / search_documents.rank / probable | 4539.51 | 0.002012 |

Один запуск, мс: среднее 1513.168680, min–max 1227.915083–2079.906708, σ 400.747257.

Один запуск, USD: среднее 0.000671, min–max 0.000574–0.000864, σ 0.000137.

[Журнал повторов](../../../predictions.jsonl)
