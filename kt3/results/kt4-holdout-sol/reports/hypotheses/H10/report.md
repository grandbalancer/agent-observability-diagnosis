# Диагностика сбоя агента

- Разбор `c47a890dec7544558b2a41c4a1aa1e6c`
- Трейс `946b94027f57464da5ee4c62252fa525`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 0.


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
| 1 | model / compose_answer / probable | 2344.42 | 0.000598 |
| 2 | model / compose_answer / probable | 1983.76 | 0.000598 |
| 3 | model / compose_answer / probable | 1951.21 | 0.000598 |
| Консенсус | model / compose_answer / probable | 6279.39 | 0.001794 |

Один запуск, мс: среднее 2093.131125, min–max 1951.206291–2344.422667, σ 178.186395.

Один запуск, USD: среднее 0.000598, min–max 0.000598–0.000598, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
