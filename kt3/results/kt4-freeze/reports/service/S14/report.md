# Диагностика сбоя агента

- Разбор `a05d84edcb934e9d9ebf606fd56c7c67`
- Трейс `9b4c81cfa7b64c608f0dbd8d1c4ce8f1`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'md'}`.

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

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.008 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `a05d84edcb934e9d9ebf606fd56c7c67`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S14.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `319169a808261aa320807bc9941cd5b0d313a1b9e517925c3911386c0e2e5482`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `cb58531efdeb44004c38589d36e53418481f309b93cae96bd89c071210efa418`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `0642685ea13e0eaa298f61e7619becd0950a72f69d0d7e4c4a6e22a8b2f4ab06`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `76724877b284dc69c5246d5b0573f579223ccd2896f9cabde76e94ef62bad9da`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5d0f92897194c006bea12e0cb912758e23ba58eaa2b4afe810cc5f64d423a222`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a5e46a5eacd4932fef8ebe9c97c4fac416970efea3c65e7866cd8cfe3e872e19`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `63e9142524964b0c9588a2f08e85d0d1f35e9bd7088b0ec4f6ab1c856abedf63`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 2148.04 | 0.000604 |
| 2 | model / compose_answer / confirmed | 1871.75 | 0.000604 |
| 3 | model / compose_answer / confirmed | 1423.08 | 0.000604 |
| Консенсус | model / compose_answer / confirmed | 5442.86 | 0.001812 |

Один запуск, мс: среднее 1814.287778, min–max 1423.080125–2148.037667, σ 298.738353.

Один запуск, USD: среднее 0.000604, min–max 0.000604–0.000604, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
