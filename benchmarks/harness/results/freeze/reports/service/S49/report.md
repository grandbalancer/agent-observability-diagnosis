# Диагностика сбоя агента

- Разбор `998c3d9bd30c429f87055f4f1938f02a`
- Трейс `b9f04bd357bc4d909ac448323b6874be`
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

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `998c3d9bd30c429f87055f4f1938f02a`, поле `replay[].overrides`.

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
| 1 | model / compose_answer / confirmed | 1233.47 | 0.000600 |
| 2 | model / compose_answer / confirmed | 1357.10 | 0.000600 |
| 3 | model / compose_answer / confirmed | 1321.57 | 0.000600 |
| Консенсус | model / compose_answer / confirmed | 3912.15 | 0.001800 |

Один запуск, мс: среднее 1304.049347, min–max 1233.474375–1357.104958, σ 51.970032.

Один запуск, USD: среднее 0.000600, min–max 0.000600–0.000600, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
