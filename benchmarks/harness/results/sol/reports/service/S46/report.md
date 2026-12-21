# Диагностика сбоя агента

- Разбор `2dbafc19d4f34c40ba636aa729d77657`
- Трейс `a5b6de5999f24b60be2c0d73c521f49a`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pdf', 'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Промпт содержит другую схему фильтров. `build_parse_prompt.output`, `git:schema`, `build_parse_prompt.output.schema` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `2dbafc19d4f34c40ba636aa729d77657`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S46.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `89c18c3ae147be138cfbb064e013b5da4884afb28c2ced82fbc99cd4baf1f6b9`)
- `git:schema` — `/code_reference/parse_schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `build_parse_prompt.output.schema` — `/trace/spans/build_parse_prompt/output/schema` (SHA-256 `8047177464aeb6ba9bf13b846d40ea1da0c550c93a2dfd58060aa5fdbbdfb57e`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `8e5f3b528fbede6dee86f571fc92239f98841113754cd4d46ef7cd27ce1790f3`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `f62c0f4601c3c215c3c7acc7cd3d51518d1a44a84027dcdd5f2ad4d8ba0bdb40`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `2165aa6b481842a35bd1b950e52edcfad8acb04571dd3b19253abb3db0ae108b`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `c2f2a857c2e3243816615d6122b466390a5cd3ecfb3df002566a3d9d708dc89a`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `115e35c55551db7fcd3313b726651ac8165f0143b191593467ed288a06d7a5a4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1704.78 | 0.000604 |
| 2 | prompt / build_parse_prompt / confirmed | 1267.92 | 0.000604 |
| 3 | prompt / build_parse_prompt / confirmed | 1479.03 | 0.000604 |
| Консенсус | prompt / build_parse_prompt / confirmed | 4451.73 | 0.001812 |

Один запуск, мс: среднее 1483.909097, min–max 1267.915708–1704.777834, σ 178.381531.

Один запуск, USD: среднее 0.000604, min–max 0.000604–0.000604, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
