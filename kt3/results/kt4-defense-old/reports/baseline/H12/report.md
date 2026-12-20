# Диагностика сбоя агента

- Разбор `18c2806f8658472e83bd4033b35b7e25`
- Трейс `864aee57bae34482a0865acd708156c5`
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

[Сохранённые значения](../../../traces/H12.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `716a67a7d69bfb5afd6a037cf5fba71af3d6bbe3b68d730cb05cc0bb26ca527b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9d7fec72429a4033b26e16d4140f1780317d2c6094d2419ab53460f56081a40c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `478cb18dbab2c5c5700436eaf9344d4bc34d0df763475cb556db13d0fb9b13aa`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8cf13a960ad5816a4d38719666fa19b62a091b8613642a24009a6da03be4935a`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `10269a4ae862d2f0f215ca52f3bf8ee012b7b7803216dff4c9ea9bc4f7471ec9`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b7791a3005bacff67b46ace155cb995ea81be67f5bcb4f22bea7a0d9db9ad796`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `1b92dd74bc58e5ef591d59b20a25c883fc38eb3c0d0ace982ceeb8e659fbb171`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 6.27 | 0.000000 |
| 2 | — / — / unresolved | 3.90 | 0.000000 |
| 3 | — / — / unresolved | 4.13 | 0.000000 |
| Консенсус | — / — / unresolved | 14.30 | 0.000000 |

Один запуск, мс: среднее 4.766625, min–max 3.903167–6.265000, σ 1.063611.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
