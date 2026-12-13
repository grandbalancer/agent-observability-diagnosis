# Диагностика сбоя агента

- Разбор `d0ddfde908c14fcebdb4a2c12eefc392`
- Трейс `f90a13fd182c4a168154d609faa41b5f`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-25'}}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context` |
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

Точные подстановки — в журнале, analysis_id `d0ddfde908c14fcebdb4a2c12eefc392`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S07.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cfef7f30cd6e73d5720b9f83f58949fd925da3accd2ab50064424bde2812ae8f`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` — `/trace/session/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `31dc19e8651194bd0f025724c174d27e178e935bc281dafc78f322f5369c3238`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `c7839f85fddba967ffb9ed26cccb5edead1ccd40abe00ca384f5a8e0479e5e36`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `d566c9ceab643a4c779b8c1feb5377814af436ec5f843c1d12073f541b8e6fde`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `7ee3507d09600a72605c9cc559613dbeda054584915ad57f6915272c900217c5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `03e3a22f491b849f866688a4bf5d4476a4adb8a4150b84c96de5df09c88bff9e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 6.35 | 0.000602 |
| 2 | prompt / build_parse_prompt / confirmed | 6.26 | 0.000602 |
| 3 | prompt / build_parse_prompt / confirmed | 6.38 | 0.000602 |
| Консенсус | prompt / build_parse_prompt / confirmed | 18.99 | 0.001806 |

Один запуск, мс: среднее 6.330305, min–max 6.260375–6.378166, σ 0.050557.

Один запуск, USD: среднее 0.000602, min–max 0.000602–0.000602, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
