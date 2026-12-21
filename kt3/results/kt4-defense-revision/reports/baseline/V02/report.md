# Диагностика сбоя агента

- Разбор `a5ccc7c4c278480e836406675f3888d8`
- Трейс `80aecb198d2349f6adc7b06e7b0824e4`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/V02.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a121fc967437c891d6c389ae619421b14d54bdbebc93aaa882fc85623fe91471`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `342865ee0a1a2214ebc79f0144353e88cdb78429e0eb609a99fead6fd24899ff`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8924927616370884f3e140c84ba4cf76c9de9ad689825047b3845bee7b3c6d9c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `4047e3178ce482ff52875e68231fb46bc37eae10cb57a6da41e9016dfe222c1f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `1d3e2be21920a676a50391c14aa39922ca9614e9815e680d4b6d382fd98b556f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `302e6773943889a88da7468e60a4ae5084449e50e1b8109db9f97e9dc6a561ed`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4462987214113b424bbabd0cb2192153e845155d3b07817c538b8941bc6a4d59`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 8.20 | 0.000000 |
| 2 | — / — / unresolved | 8.35 | 0.000000 |
| 3 | — / — / unresolved | 8.51 | 0.000000 |
| Консенсус | — / — / unresolved | 25.06 | 0.000000 |

Один запуск, мс: среднее 8.354514, min–max 8.201625–8.507166, σ 0.124737.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
