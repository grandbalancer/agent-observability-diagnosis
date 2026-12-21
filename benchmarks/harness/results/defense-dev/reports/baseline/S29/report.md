# Диагностика сбоя агента

- Разбор `78a10af20ecd497593460fa92da68588`
- Трейс `51f177fb68784cdcaa28cef61bbac6d9`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S29.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `16e35f49eacf6ba91bc693a6139c9c6c6b42e79c95a4c51c0001bbe4f12d5fec`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `41031cce34f2921812cb709fb7afa7e70ed9618805e0bf92660d2dbd11fee089`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0be1c5dae765cdda83f1ee3e1b10b0ed73ebe224923650fc232f2ec10d075464`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 5.13 | 0.000000 |
| 2 | — / — / unresolved | 4.29 | 0.000000 |
| 3 | — / — / unresolved | 4.72 | 0.000000 |
| Консенсус | — / — / unresolved | 14.15 | 0.000000 |

Один запуск, мс: среднее 4.717222, min–max 4.293916–5.132916, σ 0.342563.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
