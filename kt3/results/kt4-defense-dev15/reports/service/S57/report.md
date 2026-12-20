# Диагностика сбоя агента

- Разбор `32553c909e9c42c4b5dff1a4a9c46fd1`
- Трейс `7951999ddac643f2b5eaaf4fcf5efbc4`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.008 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S57.json)

- `session.query` из `/trace/session/query` (SHA-256 `6b42ae0c4f784a606f6ece53abff006d444124dd4ea6f4e021fef0a40dea1e5d`)
- `build_parse_prompt.output.query` из `/trace/spans/build_parse_prompt/output/query` (SHA-256 `d7d58a3eb65cc94414dcf1c47fb074b43181f4b1cb76b2fcb9bb3f115d99f314`)
- `session.context` из `/trace/session/context` (SHA-256 `d3e92f6d0f8e2ec9bbf9ce6ffc2120ab659e74e6b70a7094c3cad3642d0644f3`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `8d664d0bbd38554971337cdd2620f125a1ffd5e60c63098f0775e9ea6455ecf9`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5a32e8342b7d5de95a7db0539d76140423ac8fec9471adb98d39a3058671066a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a35e5283a7f5257de261c46ce75ce2878bfa3b83069f0df786c004a7f201bb05`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `14b11be175a7494c99bede78067323a44f7f9526f620fd4924b601c916fb8082`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c37b44508eb459528086438bf98187f8a7b165945b0078fb2f88d061b05a8185`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2a1458c69fc5c3f0564c58a0608a26f48177240429d93444ebda3736f4a649cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 2024.68 | 0.000960 |
| 2 | prompt / build_parse_prompt / confirmed | 1940.59 | 0.000890 |
| 3 | prompt / build_parse_prompt / confirmed | 2120.06 | 0.000790 |
| Консенсус | prompt / build_parse_prompt / confirmed | 6085.33 | 0.002640 |

Один запуск, мс: среднее 2028.443500, min–max 1940.593000–2120.060625, σ 73.315745.

Один запуск, USD: среднее 0.000880, min–max 0.000790–0.000960, σ 0.000070.

[Журнал повторов](../../../predictions.jsonl)
