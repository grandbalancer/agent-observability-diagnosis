# Диагностика сбоя агента

- Разбор `0141a1a5d91c42939b4cee2423b5c808`
- Трейс `400cf183258042b2b6e9a0deab5853bf`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 3.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 3 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S59.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `b225a57f89fc34fff600d95b0cb9129091f242b01705c5bec365f862ff2d8e39`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `1238fe60a57d3e2f0f319b33cdf3b1476895901e1fdfcb20ebdeceb5610206e5`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `10a7ccf7c4bbe6b83c3db3ca0fe801588e513b96b72fcf12fd17c2c01bb86250`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `97032d62a2c7f7c348691acf46b9b6cb47c8fd575ae56b80ee18ed33bedfa0c8`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `96e0d95c97bcd0109f86198b0a5499266893d8a7af845504c6803b4603e9b1ed`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `10a7ccf7c4bbe6b83c3db3ca0fe801588e513b96b72fcf12fd17c2c01bb86250`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 2391.42 | 0.000594 |
| 2 | model / parse_query / probable | 2129.88 | 0.000594 |
| 3 | model / parse_query / probable | 1956.13 | 0.000594 |
| Консенсус | model / parse_query / probable | 6477.42 | 0.001782 |

Один запуск, мс: среднее 2159.141500, min–max 1956.126375–2391.416917, σ 178.907029.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
