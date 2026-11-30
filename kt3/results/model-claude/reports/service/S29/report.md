# Диагностика сбоя агента

- Разбор `16eed5ae104e4f009b1b3e59a96fbc49`
- Трейс `2b30b96576fc47fc8395da9a86cbdee2`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `16eed5ae104e4f009b1b3e59a96fbc49`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S29.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `41031cce34f2921812cb709fb7afa7e70ed9618805e0bf92660d2dbd11fee089`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0be1c5dae765cdda83f1ee3e1b10b0ed73ebe224923650fc232f2ec10d075464`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `da570372d23c9f6f9302b14378f6f147852cc605781091361b63c4aa6458ead0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)

[Журнал повторов](../../../predictions.jsonl)
