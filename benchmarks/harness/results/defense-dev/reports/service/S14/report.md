# Диагностика сбоя агента

- Разбор `f0a2d25f4a63458cbe09df0425aeb22d`
- Трейс `ccf238d149f54e87bfdc8fc58b17155c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'md'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S14.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `319169a808261aa320807bc9941cd5b0d313a1b9e517925c3911386c0e2e5482`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `cb58531efdeb44004c38589d36e53418481f309b93cae96bd89c071210efa418`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `0642685ea13e0eaa298f61e7619becd0950a72f69d0d7e4c4a6e22a8b2f4ab06`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `76724877b284dc69c5246d5b0573f579223ccd2896f9cabde76e94ef62bad9da`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5d0f92897194c006bea12e0cb912758e23ba58eaa2b4afe810cc5f64d423a222`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a5e46a5eacd4932fef8ebe9c97c4fac416970efea3c65e7866cd8cfe3e872e19`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `63e9142524964b0c9588a2f08e85d0d1f35e9bd7088b0ec4f6ab1c856abedf63`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1146.29 | 0.000574 |
| 2 | model / compose_answer / confirmed | 1124.02 | 0.000574 |
| 3 | model / compose_answer / confirmed | 1520.78 | 0.000754 |
| Консенсус | model / compose_answer / confirmed | 3791.09 | 0.001902 |

Один запуск, мс: среднее 1263.696042, min–max 1124.018708–1520.783750, σ 182.015607.

Один запуск, USD: среднее 0.000634, min–max 0.000574–0.000754, σ 0.000085.

[Журнал повторов](../../../predictions.jsonl)
