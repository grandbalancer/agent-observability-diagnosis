# Диагностика сбоя агента

- Разбор `9231058fc13149e7ae928be0a7b0a42c`
- Трейс `5f4d25e73c3643078a8b7a0ebc2317d0`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_020`; фильтры `{'format': 'pdf'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтры разбора расходятся с принятым эталоном итога. `parse_query.input.schema`, `parse_query.output.filters` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 3/3 |

Эталон разбора по явным ограничениям запроса: `{'format': 'pdf'}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `9231058fc13149e7ae928be0a7b0a42c`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S65.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `dc5fbdba65494cbca7eead28e1c39de72af39d57b7d0704aa7ea10f962ff5ed0`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `87b08a7ab6fd6fe1e9eee5b7a3d74de5294ac3f59e7a40f9d5260b9ecfbfd50d`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4327.21 | 0.008092 |
| 2 | model / parse_query / probable | 3693.07 | 0.007852 |
| 3 | model / parse_query / probable | 4600.52 | 0.008202 |
| Консенсус | model / parse_query / probable | 12620.80 | 0.024146 |

Один запуск, мс: среднее 4206.934959, min–max 3693.068709–4600.521667, σ 380.103577.

Один запуск, USD: среднее 0.008049, min–max 0.007852–0.008202, σ 0.000146.

[Журнал повторов](../../../predictions.jsonl)
