# Диагностика сбоя агента

- Разбор `e9f6baee37e84745967a84340e846342`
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

Попытки запуска агента — 3.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 3 попыток, 0.011 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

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
| 1 | model / parse_query / probable | 1580.57 | 0.000588 |
| 2 | model / parse_query / probable | 1349.22 | 0.000588 |
| 3 | model / parse_query / probable | 1737.25 | 0.000588 |
| Консенсус | model / parse_query / probable | 4667.04 | 0.001764 |

Один запуск, мс: среднее 1555.679028, min–max 1349.216958–1737.251000, σ 159.388921.

Один запуск, USD: среднее 0.000588, min–max 0.000588–0.000588, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
