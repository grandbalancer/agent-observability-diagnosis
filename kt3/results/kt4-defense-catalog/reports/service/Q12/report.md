# Диагностика сбоя агента

- Разбор `f68045c8fea84def851f2596bbe19497`
- Трейс `163bff5b925f46bcb9a115958e838e12`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pptx'}`.

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_027` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `drink`, `laplace`, `smoothing`. `source:doc_027`, `source:doc_027.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q12.json)

- `source:doc_027` из `/source_manifest/doc_027` (SHA-256 `5548e943eddbcfd927890534469babf0848ce5ddd01d3897ac1f1f60b2f370fa`)
- `source:doc_027.query_hits` из `/source_manifest/doc_027/query_hits` (SHA-256 `a5d8c2857e60aca11047ef791711127a727f1a04684f5374b7e344084de45ade`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `7a8b7f1626b132b525c5a199e5541d21f96151553db26de6f3b66842c92a266e`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `0ae357de1eddc7664775345238991ddc2199a07cf042c447c22c86c6749abfcc`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd5790baa4843c19c4d3d262176ad8b10d75b827d1912d310b8b8b4dedd65fca`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ce060866cb19285a6107007913d7eab6652b27172542858648b51f49dbc85d5b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1557.04 | 0.000580 |
| 2 | retrieval / search_documents.rank / probable | 1233.47 | 0.000580 |
| 3 | retrieval / search_documents.rank / probable | 1191.10 | 0.000580 |
| Консенсус | retrieval / search_documents.rank / probable | 3981.61 | 0.001740 |

Один запуск, мс: среднее 1327.203375, min–max 1191.097083–1557.039958, σ 163.437190.

Один запуск, USD: среднее 0.000580, min–max 0.000580–0.000580, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
