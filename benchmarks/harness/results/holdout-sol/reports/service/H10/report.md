# Диагностика сбоя агента

- Разбор `ed97dcfdbac54f209b424c530074bffa`
- Трейс `946b94027f57464da5ee4c62252fa525`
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
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.027 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `ed97dcfdbac54f209b424c530074bffa`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H10.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `55da09e74ffb4dd5494eeb54d37f6ea0bed5052679134ebed0c57e5a42cacde8`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `45ef6a923a1b56f1dde5555eab63fe9c993fd28428fbd4c8823f5666413cf195`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `4ec150c3828477d1c8ebedb9a06deaa2a75f36a2d3c1dc55bee78dda08f2e8b6`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8464b66ea8fe235f68770aed4de7bca17435550cb3656e19dd7099e6a189397e`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `f245219d795c0c22751aed880067dd9e084be4fe344b5456ff5778e3abaa17ee`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `e18dba7059e4c40eca1120160ce6b4ebb3e274c06aeff1dc808f94c5922e1f73`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `2f06d92b6e1e88d92df3fde13bc1dd83dea270834f1956fc985404fa87469cba`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 2212.61 | 0.000598 |
| 2 | model / compose_answer / confirmed | 2509.16 | 0.000598 |
| 3 | model / compose_answer / confirmed | 2531.46 | 0.000598 |
| Консенсус | model / compose_answer / confirmed | 7253.23 | 0.001794 |

Один запуск, мс: среднее 2417.743486, min–max 2212.611959–2531.456541, σ 145.335175.

Один запуск, USD: среднее 0.000598, min–max 0.000598–0.000598, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
