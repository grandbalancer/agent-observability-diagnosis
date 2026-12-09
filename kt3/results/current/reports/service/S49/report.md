# Диагностика сбоя агента

- Разбор `e1d684f33df74f2f9c08b7c7d2426893`
- Трейс `816920c8e5e74191b60ecee74eedd1f1`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pdf'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 6.

План — до 6 попыток, 0.060 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `e1d684f33df74f2f9c08b7c7d2426893`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S49.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `c2f2a857c2e3243816615d6122b466390a5cd3ecfb3df002566a3d9d708dc89a`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `548a830e11ab6ef3756c764b0997f63bae0c9e4fc901c4ba41a4b696959abc4e`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `763f77cb1a19a703e8a8b204f5e5fcae57b6d1c12a355d0a48f5a3867432691e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `37e25f4c71113432b871e093d6d0f269e6adad8a610cd709e8f91aefcd7d880b`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `8e5f3b528fbede6dee86f571fc92239f98841113754cd4d46ef7cd27ce1790f3`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `f62c0f4601c3c215c3c7acc7cd3d51518d1a44a84027dcdd5f2ad4d8ba0bdb40`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `2165aa6b481842a35bd1b950e52edcfad8acb04571dd3b19253abb3db0ae108b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 6.76 | 0.000000 |
| 2 | model / compose_answer / confirmed | 6.70 | 0.000000 |
| 3 | model / compose_answer / confirmed | 6.62 | 0.000000 |
| Консенсус | model / compose_answer / confirmed | 20.08 | 0.000000 |

Один запуск, мс: среднее 6.694067, min–max 6.623500–6.759400, σ 0.055604.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
