# Диагностика сбоя агента

- Разбор `e89805efb8114229a5d3dd36a1b0cd33`
- Трейс `11f35cac4b7644268c489de5dc2c08a8`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_001`; фильтры `{'format': 'txt', 'filename': 'apple.txt'}`.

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

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 3/3 |

Эталон разбора по явным ограничениям запроса: `{'format': 'txt', 'filename': 'apple.txt'}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `e89805efb8114229a5d3dd36a1b0cd33`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S64.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `b9fee57932d1d6d8a49f55915737b69f2e228cc69de9b03f4854ca4ff0be568c`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `06ccc9404d3bf84ceb02afb81fba0c3a1b8224f18176429c62276e252359b45d`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4886.68 | 0.007830 |
| 2 | model / parse_query / probable | 3752.85 | 0.007830 |
| 3 | model / parse_query / probable | 3681.16 | 0.007830 |
| Консенсус | model / parse_query / probable | 12320.70 | 0.023490 |

Один запуск, мс: среднее 4106.898486, min–max 3681.157292–4886.684791, σ 552.168509.

Один запуск, USD: среднее 0.007830, min–max 0.007830–0.007830, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
