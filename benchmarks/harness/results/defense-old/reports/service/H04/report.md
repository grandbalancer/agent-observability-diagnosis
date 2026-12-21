# Диагностика сбоя агента

- Разбор `d87214888abe4e13a34d54977282d138`
- Трейс `bf6dcafa9a2a4870b6f4a425a427387d`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_040` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `lichtblick`, `mcap`. `source:doc_040`, `source:doc_040.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H04.json)

- `source:doc_040` из `/source_manifest/doc_040` (SHA-256 `c07d2946d2ff6c62a4d0035b3c029eefb2aafe3f8b5094ecc774ba05189445df`)
- `source:doc_040.query_hits` из `/source_manifest/doc_040/query_hits` (SHA-256 `3c38cb54bf5f87853896e4ab21e00d71755dd61a0a189345195259212f41706e`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `e7b3651413be951d438c14e012d9140dd078b8b3c7de9d805bb46ddd9067a494`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `be11f8755ea2cee43bc5b6c70b5c64b688ae22a5ddbfec4cc762087c8f1a378d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5c1d3682d69cde6bc9a34c412f07e81900261c320ad6d7852395d1421b1b703f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1135.21 | 0.000560 |
| 2 | retrieval / search_documents.rank / probable | 1384.65 | 0.000560 |
| 3 | retrieval / search_documents.rank / probable | 1478.69 | 0.000710 |
| Консенсус | retrieval / search_documents.rank / probable | 3998.55 | 0.001830 |

Один запуск, мс: среднее 1332.848347, min–max 1135.205084–1478.687583, σ 144.931707.

Один запуск, USD: среднее 0.000610, min–max 0.000560–0.000710, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
