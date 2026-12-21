# Диагностика сбоя агента

- Разбор `9927f6011a034230ae429fcf2e2e3680`
- Трейс `c5dbc7762a2b442a9b898f63c1e20c0c`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Не хватает `index_snapshot`, `source_access`, `tool_io`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не проверено | Нет данных |
| `search_documents` | не проверено | Нет данных |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S38.json)

- `search_documents.metadata.results_count` из `/trace/spans/search_documents/metadata/results_count` (SHA-256 `4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a71ca4d8ff1eab238e1c7154929b7664c9726592dfb49aa9e128b754377f3c3d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `14b3aa7eaf44f28acf88ba1957e43ea2cfad75a45c40066acf46312c9b42d952`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c37b44508eb459528086438bf98187f8a7b165945b0078fb2f88d061b05a8185`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2a1458c69fc5c3f0564c58a0608a26f48177240429d93444ebda3736f4a649cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.15 | 0.000000 |
| 2 | — / — / unresolved | 0.12 | 0.000000 |
| 3 | — / — / unresolved | 0.11 | 0.000000 |
| Консенсус | — / — / unresolved | 0.37 | 0.000000 |

Один запуск, мс: среднее 0.124959, min–max 0.108125–0.147709, σ 0.016693.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
