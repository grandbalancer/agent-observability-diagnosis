# Диагностика сбоя агента

- Разбор `da470bba5adf4f64b81d1481220ced30`
- Трейс `5c8645c2b7e243f98f296099264eea22`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 6.

План — до 27 попыток, 0.270 с, 0.00000 USD. Факт — 6 попыток, 0.015 с, 0.00000 USD.

Основной план — 15, резерв на ретраи — 12.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `da470bba5adf4f64b81d1481220ced30`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H07.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `33ec9b61043aaa48500c9b4e92468ec7d3076f910966f0c378e33eecfd5961d8`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `dce0a088d513d6ad32ac5d1d1ddefad6ba4932e67a17df11e7e627a7df20c4a4`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `508ac82c7f3c9e87295189cc944dd84155d6ba6b3f3d3971902ee25567482226`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `4d88f42b9701fc4ff6d889d37af1f02098606c1b4e7b0f609466bb2b88b4e782`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `bf2ecbc443d415b9d576568932777260fa7fc336a7de19ab8ccb4ad9e42a174b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cc65e4dcb6e9f34abd5d7108052190626fcf578106f64c9e6d58217efb92d908`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e9c13489bffa1df53f8b4b178c1d5240f912abaf8ce35d8f7d810bb041b1db9b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7304a31d4ed218e4585704a70b859062a88ce94b241b6a16ef69bec5a3652b64`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1592.63 | 0.000664 |
| 2 | prompt / build_answer_prompt / confirmed | 1943.70 | 0.000664 |
| 3 | prompt / build_answer_prompt / confirmed | 1735.74 | 0.000664 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5272.07 | 0.001992 |

Один запуск, мс: среднее 1757.357820, min–max 1592.631709–1943.701917, σ 144.136685.

Один запуск, USD: среднее 0.000664, min–max 0.000664–0.000664, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
