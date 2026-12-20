# Диагностика сбоя агента

- Разбор `0c5acea439fc467faac44b0d0cc1f693`
- Трейс `d3bce34049704df5b432c68d0e93dea1`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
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

[Сохранённые значения](../../../traces/S64.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `e2b25c9ff8026a7ba1d0b9506e76056572c4ab49aa0a7fe8460af674c80f2500`)
- `parse_query.output.search_text` — `/trace/spans/parse_query/output/search_text` (SHA-256 `4c847f4adc8c9daa99f989e44a1814d45be0180ce54cb1fdd70a468b83e646aa`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `b9fee57932d1d6d8a49f55915737b69f2e228cc69de9b03f4854ca4ff0be568c`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `06ccc9404d3bf84ceb02afb81fba0c3a1b8224f18176429c62276e252359b45d`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `b4d7b7928331a8b105f1dcae0acc8a9b08ba60df668c54e83d4dc84218bf0288`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `b9fee57932d1d6d8a49f55915737b69f2e228cc69de9b03f4854ca4ff0be568c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 3648.68 | 0.000594 |
| 2 | model / parse_query / probable | 2073.95 | 0.000594 |
| 3 | model / parse_query / probable | 2216.38 | 0.000594 |
| Консенсус | model / parse_query / probable | 7939.01 | 0.001782 |

Один запуск, мс: среднее 2646.337152, min–max 2073.948583–3648.684833, σ 711.147989.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
