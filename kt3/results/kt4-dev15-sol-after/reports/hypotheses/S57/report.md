# Диагностика сбоя агента

- Разбор `b2c50a93f3464f7eae2d005dd9c9845e`
- Трейс `2097678be09d47b9836ddcef0a46c2f3`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'docx'}`.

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

[Сохранённые значения](../../../traces/S57.json)

- `session.query` — `/trace/session/query` (SHA-256 `6b42ae0c4f784a606f6ece53abff006d444124dd4ea6f4e021fef0a40dea1e5d`)
- `build_parse_prompt.output.query` — `/trace/spans/build_parse_prompt/output/query` (SHA-256 `d7d58a3eb65cc94414dcf1c47fb074b43181f4b1cb76b2fcb9bb3f115d99f314`)
- `session.context` — `/trace/session/context` (SHA-256 `d3e92f6d0f8e2ec9bbf9ce6ffc2120ab659e74e6b70a7094c3cad3642d0644f3`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8d664d0bbd38554971337cdd2620f125a1ffd5e60c63098f0775e9ea6455ecf9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5a32e8342b7d5de95a7db0539d76140423ac8fec9471adb98d39a3058671066a`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a35e5283a7f5257de261c46ce75ce2878bfa3b83069f0df786c004a7f201bb05`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `14b11be175a7494c99bede78067323a44f7f9526f620fd4924b601c916fb8082`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `c37b44508eb459528086438bf98187f8a7b165945b0078fb2f88d061b05a8185`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2a1458c69fc5c3f0564c58a0608a26f48177240429d93444ebda3736f4a649cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 3120.02 | 0.000610 |
| 2 | prompt / build_parse_prompt / probable | 2770.80 | 0.000610 |
| 3 | prompt / build_parse_prompt / probable | 3108.81 | 0.000610 |
| Консенсус | prompt / build_parse_prompt / probable | 8999.64 | 0.001830 |

Один запуск, мс: среднее 2999.880500, min–max 2770.803458–3120.023708, σ 162.046559.

Один запуск, USD: среднее 0.000610, min–max 0.000610–0.000610, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
