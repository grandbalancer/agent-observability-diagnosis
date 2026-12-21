# Диагностика сбоя агента

- Разбор `ab446bd1d3af4972a3ad65d53fb36619`
- Трейс `da919ef0773e45cfa9fc0183bdd85f93`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S55.json)

- `session.query` — `/trace/session/query` (SHA-256 `fce18dc5413e76f713e7e5f23763874629ccf7060eb53d850ce2e86b61601b88`)
- `build_parse_prompt.output.query` — `/trace/spans/build_parse_prompt/output/query` (SHA-256 `e4fea5121f59ad0f0c3092c207bd72e12b21e87790a91a88f230408a623ded5c`)
- `session.context` — `/trace/session/context` (SHA-256 `edc8b4a2ef8041b47fafef6b1e3da7850871341fac7e9f563df2ea4a24b2dc72`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `45bb60e650cfef71da590b599ecb2f3716dbcd16772b59f73846e49561fa368a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `8befa9c101944a372c33bc7c16327f59821affe3ad3185ca07fdd0286d577b37`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `27ebdc9e9960a7b2214179ed0b0bec04e3a7228b8a3394cb1778d0420e7c19dc`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `e6423423daf76f0e3aece7d58d68beeb38885354df7d3dfe0f91e8b4fa163749`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `158e0cbe8396c1e26842d8373b65faba25c6d5369972dedc443d274a0fd82401`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0e1c4d59ecdc8a4c2b59c1537c32e3a1beaa28da457a1a8d13597ae9fd976a96`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2623.76 | 0.000610 |
| 2 | prompt / build_parse_prompt / probable | 1889.38 | 0.000610 |
| 3 | prompt / build_parse_prompt / probable | 1994.74 | 0.000610 |
| Консенсус | prompt / build_parse_prompt / probable | 6507.88 | 0.001830 |

Один запуск, мс: среднее 2169.294042, min–max 1889.382041–2623.759875, σ 324.221613.

Один запуск, USD: среднее 0.000610, min–max 0.000610–0.000610, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
