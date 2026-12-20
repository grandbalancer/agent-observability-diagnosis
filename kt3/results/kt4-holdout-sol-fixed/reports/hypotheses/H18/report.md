# Диагностика сбоя агента

- Разбор `a423e75992bc4424ac2a03f9297b6341`
- Трейс `cc1d53e88421461c9d225061da335e19`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pdf'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.filters`, `build_parse_prompt.output`, `parse_query.input` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H18.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `5eec33e3b0c07934c98b449b6b19127b3780edf1c74e16eac980db7d84c9123d`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `ca110b41f978d449944b2dd99bc0802b36b3edd3ecf548f6d0b089118947fb32`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `ca110b41f978d449944b2dd99bc0802b36b3edd3ecf548f6d0b089118947fb32`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1f2dc381c417adeb29feb52edac6cd6f17406dfd86957f54e2ccfb4838d5b94d`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1751.60 | 0.000588 |
| 2 | model / parse_query / probable | 2113.22 | 0.000588 |
| 3 | model / parse_query / probable | 1930.99 | 0.000588 |
| Консенсус | model / parse_query / probable | 5795.82 | 0.001764 |

Один запуск, мс: среднее 1931.938472, min–max 1751.603250–2113.219917, σ 147.630902.

Один запуск, USD: среднее 0.000588, min–max 0.000588–0.000588, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
