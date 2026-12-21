# Диагностика сбоя агента

- Разбор `08e9cd8d023642ad94bad2c439bba8e8`
- Трейс `0316314a88a2462c959d3bb86cf14379`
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
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 3.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 3 попыток, 0.002 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S72.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `3ac5f93d5737027004957a0b564f2e10638d43cfb84578d01669ff2a5a5188ed`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `0b6c5c687ba57904228b22222265e81b0fdb06029b415616630c97a0b5ee04e9`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `0b6c5c687ba57904228b22222265e81b0fdb06029b415616630c97a0b5ee04e9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `20616dfd48697aa52f4546ddd11bced215fdbb535f49ae61192ce665c02082ec`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `43eca62fa2132cca20ee4a0e1d5dd95021b2284d2fec3c641007b3c8f5ebedd8`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `06e5eaa1830480bb03b4d2694ddc0194a4db67e003ef8e4b1757816043b379fe`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e86ce33368f4c0f9176696a40771640afa8c798c698e9d1c5084f0ee336b0846`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1863.15 | 0.000588 |
| 2 | model / parse_query / probable | 1792.28 | 0.000588 |
| 3 | model / parse_query / probable | 1613.18 | 0.000588 |
| Консенсус | model / parse_query / probable | 5268.61 | 0.001764 |

Один запуск, мс: среднее 1756.203680, min–max 1613.180291–1863.146042, σ 105.189035.

Один запуск, USD: среднее 0.000588, min–max 0.000588–0.000588, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
