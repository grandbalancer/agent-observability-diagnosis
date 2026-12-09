# Диагностика сбоя агента

- Разбор `788fc820646e4634ad4f796a534d52a3`
- Трейс `003723f640ca4f6c85b21beaebf882d0`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_059`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 6 попыток, 0.060 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `788fc820646e4634ad4f796a534d52a3`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S25.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `00dae4b1b04339cc72decab630d9b0ec32d3eb805bdc1d4f55522d8cb1b1bc12`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `25c38885df53fabdfb3594976cf8d480b346094e56abd5104407ce088d000ddf`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `3cd1ed1fc4b4c3d0b06d2c1507525d8efbea6f272f01e364255dcefa7e98a42d`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `2580d1b77018d535052d266503134c85f33c135fcbdd71efb976ef92dd325ddd`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a45cb2c754379941a510c649f36b03de25623aa4e393b4652bd4603325c9ce49`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `dac20ec185d019363ec11ae7c7c9a984a559059e140809d54cf7176cfc3fb37b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `76abf48d6e9fa53397696498dc38c5d3ccd9594e4138a81b6c497ec81cb07b05`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `6df2c8c8ef6d51f83560f3131f133c715ed3ea31a942350cb926b45443b5b323`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 7.75 | 0.000000 |
| 2 | prompt / build_answer_prompt / confirmed | 7.65 | 0.000000 |
| 3 | prompt / build_answer_prompt / confirmed | 7.64 | 0.000000 |
| Консенсус | prompt / build_answer_prompt / confirmed | 23.04 | 0.000000 |

Один запуск, мс: среднее 7.680833, min–max 7.635900–7.752000, σ 0.050898.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
