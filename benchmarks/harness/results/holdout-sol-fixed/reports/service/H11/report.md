# Диагностика сбоя агента

- Разбор `ff0a542ac0c3482dab4312494ecc8ba4`
- Трейс `b4a022168e2d43f899d6ff0a9eac36de`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `refuse`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 10.

План — до 20 попыток, 0.200 с, 0.00000 USD. Факт — 10 попыток, 0.037 с, 0.00000 USD.

Основной план — 10, резерв на ретраи — 10.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 5 | 5 | 5 | 0/5 |

Эталон разбора по явным ограничениям запроса: `{}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `ff0a542ac0c3482dab4312494ecc8ba4`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H11.json)

- `parse_query.output.action` — `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `b8cee6d9376207994ac9c89691cd9224ea523625ed4a54b702b111ebf4c4aa66`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e6d4189c24ce6c4b7adbdcbcf94374408d93be3dac8caf62192d0b09dbe35b54`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 11474.60 | 0.008100 |
| 2 | model / parse_query / probable | 4964.33 | 0.007770 |
| 3 | model / parse_query / probable | 11528.36 | 0.008220 |
| Консенсус | model / parse_query / probable | 27967.29 | 0.024090 |

Один запуск, мс: среднее 9322.429375, min–max 4964.330625–11528.357958, σ 3081.719328.

Один запуск, USD: среднее 0.008030, min–max 0.007770–0.008220, σ 0.000190.

[Журнал повторов](../../../predictions.jsonl)
