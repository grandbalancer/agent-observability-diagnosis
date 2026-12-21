# Диагностика сбоя агента

- Разбор `6f10043674204c748dfde29a3ddb899f`
- Трейс `b82698abaa1b4b0194182a848ab86995`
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

[Сохранённые значения](../../../traces/V01.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ba6acbf76d5fb4dd91da1e11025d7761a5f2124edb87defd48ebc9e32a8c58cc`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a870e144a40664ae13845aea5073a5ad1c6e292ed3bdab6d6fc2201ff7b6422f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c82160eba91d0106eded51bec891e12091807de43e9c658a7936d14bd7c9462d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `22b9b2b3229a90cf6578050fd7b74e74f4dc7bc08025f5addc508ed0e45ef445`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `33282aeb66da25e9e7ac4abd97e09a4dd6c6a68e47237bc5869e95f3d7e72782`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `46c85074475586fe75137e88be05e7229eb1132d40da178650da6e9e5e0c0566`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3450b0812875178b5e67f67d0b1bdb14d69e620cbf0885672aff60f8ba0de9ae`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 34.58 | 0.000000 |
| 2 | — / — / unresolved | 32.37 | 0.000000 |
| 3 | — / — / unresolved | 33.37 | 0.000000 |
| Консенсус | — / — / unresolved | 100.32 | 0.000000 |

Один запуск, мс: среднее 33.440292, min–max 32.374208–34.579000, σ 0.901566.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
