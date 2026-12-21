# Диагностика сбоя агента

- Разбор `9467aaf03a744b778e8d3db25c9abff8`
- Трейс `51f177fb68784cdcaa28cef61bbac6d9`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S29.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `41031cce34f2921812cb709fb7afa7e70ed9618805e0bf92660d2dbd11fee089`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0be1c5dae765cdda83f1ee3e1b10b0ed73ebe224923650fc232f2ec10d075464`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `da570372d23c9f6f9302b14378f6f147852cc605781091361b63c4aa6458ead0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 1740.38 | 0.000856 |
| 2 | model / compose_answer / probable | 1665.25 | 0.000766 |
| 3 | model / compose_answer / probable | 1730.04 | 0.000876 |
| Консенсус | model / compose_answer / probable | 5135.68 | 0.002498 |

Один запуск, мс: среднее 1711.891972, min–max 1665.247292–1740.384750, σ 33.251848.

Один запуск, USD: среднее 0.000833, min–max 0.000766–0.000876, σ 0.000048.

[Журнал повторов](../../../predictions.jsonl)
