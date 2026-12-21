# Диагностика сбоя агента

- Разбор `91901b6e3c0b43eb9ce7c87b237a2b02`
- Трейс `8892e088010b41c49d0e33a9d6bc5ff2`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы ссылка на позицию в списке и пустая история диалога, действие `clarify`.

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

[Сохранённые значения](../../../traces/Q48.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `389d8d3ce6fd3916271ab51e852b2491be7b2a0a40a0d8477ce388bac2fd3f71`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `87e40059e26e39f17768884af22d4b1c6aea49748c48c7b8ef4fcf3a73f26584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6d433b5f31470a249838bc09d4ad0eb2992eed065980390c9b85f807d1a68d4`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1223802634348ccc7ef03dfa2cf7b6a9008e44b14a7a379e6278386aa50aaee4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6dccad2637667ca40fc5e9ff58b233486388aceb31def576ccb874a228554d0`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 8.41 | 0.000000 |
| 2 | — / — / unresolved | 4.05 | 0.000000 |
| 3 | — / — / unresolved | 3.86 | 0.000000 |
| Консенсус | — / — / unresolved | 16.32 | 0.000000 |

Один запуск, мс: среднее 5.438889, min–max 3.858458–8.409250, σ 2.101802.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
