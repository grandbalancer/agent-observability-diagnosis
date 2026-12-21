# Диагностика сбоя агента

- Разбор `be1168ec276e402ea49bde5bd33cf346`
- Трейс `9d0889f47c974ea9a28bec4299d68de2`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Недостающие данные — `index_snapshot`, `source_access`, `tool_io`

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | не проверено | — |
| `search_documents` | не проверено | — |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S38.json)

- `search_documents.metadata.results_count` — `/trace/spans/search_documents/metadata/results_count` (SHA-256 `4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a71ca4d8ff1eab238e1c7154929b7664c9726592dfb49aa9e128b754377f3c3d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `14b3aa7eaf44f28acf88ba1957e43ea2cfad75a45c40066acf46312c9b42d952`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `c37b44508eb459528086438bf98187f8a7b165945b0078fb2f88d061b05a8185`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2a1458c69fc5c3f0564c58a0608a26f48177240429d93444ebda3736f4a649cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.14 | 0.000000 |
| 2 | — / — / unresolved | 0.10 | 0.000000 |
| 3 | — / — / unresolved | 0.08 | 0.000000 |
| Консенсус | — / — / unresolved | 0.32 | 0.000000 |

Один запуск, мс: среднее 0.105319, min–max 0.083542–0.135916, σ 0.022272.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
