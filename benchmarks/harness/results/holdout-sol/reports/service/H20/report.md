# Диагностика сбоя агента

- Разбор `babc7838dfa949528dfea5360d3f6d3a`
- Трейс `9a665bf4c9724d78baea3b2d6b86282f`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Вторые причины — `compose_answer` (needed)

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. `search_documents.level`, `search_documents.status_message` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 15.

План — до 27 попыток, 0.270 с, 0.00000 USD. Факт — 15 попыток, 0.035 с, 0.00000 USD.

Основной план — 15, резерв на ретраи — 12.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 3/3 |
| search_documents, compose_answer | 3 | 3 | 3 | 0/3 |
- Без `search_documents` неверных итогов 3/3, необходимость подстановки — `needed`.
- Без `compose_answer` неверных итогов 3/3, необходимость подстановки — `needed`.

Точные подстановки — в журнале, analysis_id `babc7838dfa949528dfea5360d3f6d3a`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H20.json)

- `search_documents.level` — `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` — `/trace/spans/search_documents/status_message` (SHA-256 `492bd0204b74443b7d8d36be9d38f139bd23776b1b1762051c15b89705768595`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `5e4897a09224f9965e547fe5f4fc46b8d1ebd9fd837fdfbb6749b7308e096591`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f0907906bb28ae17683c491a371b5feb491d3005de949764ced4b0a6742eb66a`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `c88e1a83a2cb44c0b789abd201e0abe2008eea32d6b92111167abdb417d7c904`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `bdeaebf1ecb1f38fcee58ea24406de406edbd44a2c811f110074d4fb7779dc99`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `831ed4f9597e82222a9c7654c3c20b9f127bfa06d795766561d3f77f78ea9668`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `9b98eaf6988d5dc011d1e6356846b6146ddcfd970beb5e5e858969ac0bb8c353`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `3e9a6e24386ec0e521a61425f722a4366d30fd722eb5c533965bdeb805895ac7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2448.10 | 0.000656 |
| 2 | tool / search_documents / confirmed | 2012.98 | 0.000656 |
| 3 | tool / search_documents / confirmed | 6283.66 | 0.001586 |
| Консенсус | tool / search_documents / confirmed | 10744.74 | 0.002898 |

Один запуск, мс: среднее 3581.579944, min–max 2012.978916–6283.660500, σ 1918.899368.

Один запуск, USD: среднее 0.000966, min–max 0.000656–0.001586, σ 0.000438.

[Журнал повторов](../../../predictions.jsonl)
