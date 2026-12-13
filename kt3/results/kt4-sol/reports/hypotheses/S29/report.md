# Диагностика сбоя агента

- Разбор `af32f6660eb24024ba2b265c26006dd4`
- Трейс `4c69ea73a4ca4af3bbd0952b648c6f6c`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S29.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `41031cce34f2921812cb709fb7afa7e70ed9618805e0bf92660d2dbd11fee089`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0be1c5dae765cdda83f1ee3e1b10b0ed73ebe224923650fc232f2ec10d075464`)
- `compose_answer.input` — `/trace/spans/compose_answer/input` (SHA-256 `da570372d23c9f6f9302b14378f6f147852cc605781091361b63c4aa6458ead0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 1367.13 | 0.000596 |
| 2 | model / compose_answer / probable | 1702.51 | 0.000596 |
| 3 | model / compose_answer / probable | 1291.90 | 0.000596 |
| Консенсус | model / compose_answer / probable | 4361.54 | 0.001788 |

Один запуск, мс: среднее 1453.845903, min–max 1291.904125–1702.506250, σ 178.491100.

Один запуск, USD: среднее 0.000596, min–max 0.000596–0.000596, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
