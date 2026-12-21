# Диагностика сбоя агента

- Разбор `bca568b23f974b699a714cae73f5eef7`
- Трейс `fc0ca847b8f64812b9e60e0539dff453`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.026 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `bca568b23f974b699a714cae73f5eef7`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H12.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b7791a3005bacff67b46ace155cb995ea81be67f5bcb4f22bea7a0d9db9ad796`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `1b92dd74bc58e5ef591d59b20a25c883fc38eb3c0d0ace982ceeb8e659fbb171`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `70839e5a02e5500bcf9a44eea6268ca28d053ec8daf106bd2d7aed6b58729dec`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `9d7fec72429a4033b26e16d4140f1780317d2c6094d2419ab53460f56081a40c`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `478cb18dbab2c5c5700436eaf9344d4bc34d0df763475cb556db13d0fb9b13aa`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `8cf13a960ad5816a4d38719666fa19b62a091b8613642a24009a6da03be4935a`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `10269a4ae862d2f0f215ca52f3bf8ee012b7b7803216dff4c9ea9bc4f7471ec9`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1707.81 | 0.000594 |
| 2 | model / compose_answer / confirmed | 2040.52 | 0.000594 |
| 3 | model / compose_answer / confirmed | 1740.00 | 0.000594 |
| Консенсус | model / compose_answer / confirmed | 5488.33 | 0.001782 |

Один запуск, мс: среднее 1829.443861, min–max 1707.810709–2040.517000, σ 149.828796.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
