# Диагностика сбоя агента

- Разбор `5f94174012de4612ad929d6fff9839b5`
- Трейс `1576d68dd0e24574a7bae68aaa1d7aac`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pptx'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.filters`, `build_parse_prompt.output`, `parse_query.input` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S15.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `80a9f50a0dfc08cc9d2ac23a701a9139cb435dd22923da92f84292fce2615568`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `adec53dce46147425827bbb1ae70b841204665a060ecde580dabfe4961ba1e8e`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1800.82 | 0.000592 |
| 2 | model / parse_query / probable | 1309.09 | 0.000592 |
| 3 | model / parse_query / probable | 2254.49 | 0.000592 |
| Консенсус | model / parse_query / probable | 5364.40 | 0.001776 |

Один запуск, мс: среднее 1788.133194, min–max 1309.085084–2254.491666, σ 386.064909.

Один запуск, USD: среднее 0.000592, min–max 0.000592–0.000592, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
