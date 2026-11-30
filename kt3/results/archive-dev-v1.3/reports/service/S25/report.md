# Диагностика сбоя агента

- Разбор `3c355c19d8814c59b915b9bcc48bab26`
- Трейс `7382bf23bbcd49f9958712e070aa76b7`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S25.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `00dae4b1b04339cc72decab630d9b0ec32d3eb805bdc1d4f55522d8cb1b1bc12`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `25c38885df53fabdfb3594976cf8d480b346094e56abd5104407ce088d000ddf`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a45cb2c754379941a510c649f36b03de25623aa4e393b4652bd4603325c9ce49`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `dac20ec185d019363ec11ae7c7c9a984a559059e140809d54cf7176cfc3fb37b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `76abf48d6e9fa53397696498dc38c5d3ccd9594e4138a81b6c497ec81cb07b05`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `3cd1ed1fc4b4c3d0b06d2c1507525d8efbea6f272f01e364255dcefa7e98a42d`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `6df2c8c8ef6d51f83560f3131f133c715ed3ea31a942350cb926b45443b5b323`)

[Журнал повторов](../../../predictions.jsonl)
