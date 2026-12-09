# Диагностика сбоя агента

- Разбор `562c4869475f498aa7d5d4b9226fb1a9`
- Трейс `1d3b6331c49e4f7286a4fc9f3d6df943`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Версия или текст шаблона расходится с закреплённым шаблоном. `build_parse_prompt.metadata.prompt_version`, `build_parse_prompt.output`, `git:prompts/parse.md` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 3.

План — до 6 попыток, 0.060 с, 0.00000 USD. Факт — 3 попыток, 0.002 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S26.json)

- `build_parse_prompt.metadata.prompt_version` — `/trace/spans/build_parse_prompt/metadata/prompt_version` (SHA-256 `1910cf36a7ad3339a58609a50620b2590b712f41f4fd8c9f8998daace1b33fb9`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `890d402c7bc702034dd8585d99148ff27fa9f4e0748e94d197b8dfe9e53dbbc6`)
- `git:prompts/parse.md` — `/code_reference/parse_template` (SHA-256 `aa0b3540893fb04ab629cecefba7ca7e5d5870b6ccb085d9f7a502c7ffd7b564`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0b3553d7acd671827bf30149aef7c0a5c026bcb20f075cd8f13a4585c853d3a0`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `686591e6b6319c884f7489dafe60cd3080058d1f5bcd3302fe498361f4ce2930`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `0b42b7b65d7b51da3e1561387be9da202964fb91a3a300e93923770bbf967da1`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `0c74010c56f9da6aeb4b44525075c7f241c4433cfc4b8d469afbcb8b8ca229b5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0289d9fef7bd661df1fa0d2107c3c1aeb62596e9e059f521d13ed3659f779906`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 3.33 | 0.000000 |
| 2 | prompt / build_parse_prompt / probable | 3.29 | 0.000000 |
| 3 | prompt / build_parse_prompt / probable | 3.10 | 0.000000 |
| Консенсус | prompt / build_parse_prompt / probable | 9.72 | 0.000000 |

Один запуск, мс: среднее 3.239367, min–max 3.096400–3.331100, σ 0.102436.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
