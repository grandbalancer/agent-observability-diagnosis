# Диагностика сбоя агента

- Разбор `7b224e4a24f84ca197f9a4f368823c9f`
- Трейс `945681cdfaa84c999891ccfd64c49249`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.017 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H10.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `55da09e74ffb4dd5494eeb54d37f6ea0bed5052679134ebed0c57e5a42cacde8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `45ef6a923a1b56f1dde5555eab63fe9c993fd28428fbd4c8823f5666413cf195`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `4ec150c3828477d1c8ebedb9a06deaa2a75f36a2d3c1dc55bee78dda08f2e8b6`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `8464b66ea8fe235f68770aed4de7bca17435550cb3656e19dd7099e6a189397e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f245219d795c0c22751aed880067dd9e084be4fe344b5456ff5778e3abaa17ee`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `e18dba7059e4c40eca1120160ce6b4ebb3e274c06aeff1dc808f94c5922e1f73`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2f06d92b6e1e88d92df3fde13bc1dd83dea270834f1956fc985404fa87469cba`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 2041.50 | 0.000768 |
| 2 | model / compose_answer / confirmed | 1905.49 | 0.000798 |
| 3 | model / compose_answer / confirmed | 1958.08 | 0.000758 |
| Консенсус | model / compose_answer / confirmed | 5905.07 | 0.002324 |

Один запуск, мс: среднее 1968.356444, min–max 1905.487791–2041.500791, σ 56.000455.

Один запуск, USD: среднее 0.000775, min–max 0.000758–0.000798, σ 0.000017.

[Журнал повторов](../../../predictions.jsonl)
