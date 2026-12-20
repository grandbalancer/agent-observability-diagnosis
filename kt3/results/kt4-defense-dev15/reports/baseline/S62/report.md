# Диагностика сбоя агента

- Разбор `1316cc70a3814ef3ac494a646f86e407`
- Трейс `34a88764612149ed96cb22928b75e7eb`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_006`.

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

[Сохранённые значения](../../../traces/S62.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `d1b09891f4d51619dbe61403c7d457ff9534257cf32ddbb14317034a0bfc6370`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ddb698590f405788bdfc91153d778d48be7529b63d64b15f1b6005e4de6638`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3d4f7b5861766c1ed9d6e600d5471729cf77555481d7d9682e38b167c9807fa8`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `02d56dac7466939ac1d35aa0d9be77c5a85820b1a0411f3b66a5a3ab7c048c4e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `20208fee563e39d9ad9bfa1b1d5afded531c3e7a368dadf5c791eecbffae6117`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `532b491a8ea4cd5b6947d9b0567bbfdf59156de68d77d85783abbb61a01ba6e0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `b746f376566c17459f54c0b8a38e7406186774112497552d3d974cd6ae2866a6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.28 | 0.000000 |
| 2 | — / — / unresolved | 2.92 | 0.000000 |
| 3 | — / — / unresolved | 3.18 | 0.000000 |
| Консенсус | — / — / unresolved | 9.38 | 0.000000 |

Один запуск, мс: среднее 3.126611, min–max 2.924167–3.275250, σ 0.148293.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
