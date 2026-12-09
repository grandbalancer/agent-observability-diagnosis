# Диагностика сбоя агента

- Разбор `26bc86113f1745d7a6bca83d41f34ec5`
- Трейс `f1ade1d802a54430bc5473cc0a269bf6`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pptx'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 6 попыток, 0.060 с, 0.00000 USD. Факт — 6 попыток, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `26bc86113f1745d7a6bca83d41f34ec5`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S45.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `6c981ff1db0ee2a0361cac8a0d66e52c62483caa18a5c3fd4c4673123178b3d1`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b218b74102fa84ef2bc57887ae30415c30b2054f2a927c2c6525fa9296ba5615`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `12aaa9bdb2f03dde3cc9c11f19f4fb7b56a59ef12edb7721bbcc5ed821b90ee9`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f579026fdc3674a392150aa23ceff5069909a793e51b0ea4456acf6e098910c6`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `9ecab842ae95795df1bad8b3de4d9dd5e785cf0eab36937d8c9564b7b6089c06`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `4321a7029a78fe1d37ca88f91a2001512fd44fe21feb0715abf01b28981c2749`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `4f2abf58b117190e1197810c565fc1d44c78b55f71f2c6a9390db9507af3fadd`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 6.63 | 0.000000 |
| 2 | prompt / build_answer_prompt / confirmed | 5.28 | 0.000000 |
| 3 | prompt / build_answer_prompt / confirmed | 5.39 | 0.000000 |
| Консенсус | prompt / build_answer_prompt / confirmed | 17.30 | 0.000000 |

Один запуск, мс: среднее 5.767833, min–max 5.283500–6.626300, σ 0.608692.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
