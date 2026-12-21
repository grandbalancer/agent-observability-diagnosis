# Диагностика сбоя агента

- Разбор `49ea4a5a34244ada902ba9e3bbe65ed5`
- Трейс `1771311313554b68b2b82afd80cb4b2d`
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

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 3 попыток, 0.003 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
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
| 1 | prompt / build_parse_prompt / probable | 1405.39 | 0.000588 |
| 2 | prompt / build_parse_prompt / probable | 1611.83 | 0.000588 |
| 3 | prompt / build_parse_prompt / probable | 12956.29 | 0.000588 |
| Консенсус | prompt / build_parse_prompt / probable | 15973.50 | 0.001764 |

Один запуск, мс: среднее 5324.500153, min–max 1405.387250–12956.287458, σ 5397.146611.

Один запуск, USD: среднее 0.000588, min–max 0.000588–0.000588, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
