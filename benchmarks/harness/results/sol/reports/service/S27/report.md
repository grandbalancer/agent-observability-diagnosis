# Диагностика сбоя агента

- Разбор `1bfff08cb3fa4d329da6f609aac48ca0`
- Трейс `810dec101ffa418399c844aa9acf2728`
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

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Эталон разбора по явным ограничениям запроса: `{}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `1bfff08cb3fa4d329da6f609aac48ca0`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S27.json)

- `parse_query.output.action` — `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `55f1b18170f83714227cd3a1562f6e961a6c2cb4787cc01447b7902b2616949d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `65f8ad64814a37ec6650afad259927f48505387ee946973d80bbdf611a7477ae`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `e7075bbcee4b786863ee058248fbe40d02c423fbade6eb1b7194760fd32bfbd2`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `cc43917f3dd1e9049be94e4b117ec7f15fb114de352d2cd2889aa4be188bf2f5`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b232c7bf658f991ab0a4debe566b485a6b9652a1b7b0bb006ed2fac8b76574ef`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `be4f2ebb06dfcf86d380b4093a7a0bf12440dc669b5e93d112e1a5a10350430c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4090.49 | 0.008060 |
| 2 | model / parse_query / probable | 4329.94 | 0.007830 |
| 3 | model / parse_query / probable | 3252.69 | 0.007830 |
| Консенсус | model / parse_query / probable | 11673.12 | 0.023720 |

Один запуск, мс: среднее 3891.040375, min–max 3252.688042–4329.938792, σ 461.846795.

Один запуск, USD: среднее 0.007907, min–max 0.007830–0.008060, σ 0.000108.

[Журнал повторов](../../../predictions.jsonl)
