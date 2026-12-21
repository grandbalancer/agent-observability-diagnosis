# Диагностика сбоя агента

- Разбор `a7ed6846fb894292a8bde20d96b2d883`
- Трейс `9ce2fdbe10eb44969e2fcf0d7beb20df`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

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

[Сохранённые значения](../../../traces/V23.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b39ca8344d1d0a267954241f218e22559f9c36e79e8aaa55c714de9e74ea78ac`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f611f155a8ac38c4c26a655b95d47a94e741048d540667885f064e662c855d11`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `adf9d9692d9d2603940d6e5d3e594788f7c06362b07386732e3283262bdb4f27`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `01f27780fd0b7580cf0f3730b9ccf167236d30109fe3ce399cfea59da5d4ea72`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0f9dd445c4cf723465fa70df650f33eb3d8f275b0c0030f43f2070b8950820e3`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `67ab5cdc6dbe08a3931ae8d744b8a4fa820a00607025354fe9e3d4ac20133444`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9504eb40d20a393a2f6f0d8ffca7cac95dcadf8f6ec8bf80dad1e84dde7c1764`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.78 | 0.000000 |
| 2 | — / — / unresolved | 3.99 | 0.000000 |
| 3 | — / — / unresolved | 3.66 | 0.000000 |
| Консенсус | — / — / unresolved | 11.43 | 0.000000 |

Один запуск, мс: среднее 3.808778, min–max 3.657209–3.993500, σ 0.139277.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
