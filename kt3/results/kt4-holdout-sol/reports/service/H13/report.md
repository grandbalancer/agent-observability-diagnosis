# Диагностика сбоя агента

- Разбор `508490db171446f8b1212457ffa64f13`
- Трейс `00243925c738407a86492f3626c64b3a`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.036 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `508490db171446f8b1212457ffa64f13`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H13.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `8986f6f6dda67d0a1800dab0809352baace33e2dbd2110c0ee6daf2f3c9b744c`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cd4b3fc799007dd57194f79f1108495dbe3f79de785cf067e702d49e684cd4b6`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1414a89025d36f83fadc2103ed6fb79873b3b8c52732c09f8b27114e247bebce`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `635051402c45e69776920c0549d1df7a2ee65c42bd8700a61cbd8ea695de1c48`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7a85e2aa9fbad23a71c27b51119b7f613d9a9f072dd6d9cb6b0f6e3b3bc2d59f`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `4c0002ed25097199ed00c49f4332872f67dc6c117adfc0649705b360fa478abb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `23d1554d7d83729adff10703176a8f51842c8ec9e959413bbf0a0a83392b1ffb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1985.64 | 0.000582 |
| 2 | tool / search_documents / confirmed | 2017.54 | 0.000582 |
| 3 | tool / search_documents / confirmed | 2251.81 | 0.000582 |
| Консенсус | tool / search_documents / confirmed | 6254.99 | 0.001746 |

Один запуск, мс: среднее 2084.996791, min–max 1985.640625–2251.811333, σ 118.672338.

Один запуск, USD: среднее 0.000582, min–max 0.000582–0.000582, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
