# Диагностика сбоя агента

- Разбор `f99205089c9b4c9ba394183396b1b45c`
- Трейс `564a075828c0430f96fdab633a1d03ad`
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

[Сохранённые значения](../../../traces/S65.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `1fe278a7b924e37806f84ba924fe2f39be0dd2d08f590934ae0511860f19e41a`)
- `parse_query.output.search_text` — `/trace/spans/parse_query/output/search_text` (SHA-256 `f42dab2a846b6ca4874a3e3e18348f399474e1fe1c51d5931d33b75d0f8b6fec`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `dc5fbdba65494cbca7eead28e1c39de72af39d57b7d0704aa7ea10f962ff5ed0`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `87b08a7ab6fd6fe1e9eee5b7a3d74de5294ac3f59e7a40f9d5260b9ecfbfd50d`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `d1b8a334669f52ef30d92de4e9b8c1062878057a4b26447277c89537aaa41d67`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `dc5fbdba65494cbca7eead28e1c39de72af39d57b7d0704aa7ea10f962ff5ed0`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 2637.70 | 0.000596 |
| 2 | model / parse_query / probable | 2544.13 | 0.000596 |
| 3 | model / parse_query / probable | 2596.66 | 0.000596 |
| Консенсус | model / parse_query / probable | 7778.49 | 0.001788 |

Один запуск, мс: среднее 2592.829445, min–max 2544.133042–2637.696500, σ 38.292977.

Один запуск, USD: среднее 0.000596, min–max 0.000596–0.000596, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
