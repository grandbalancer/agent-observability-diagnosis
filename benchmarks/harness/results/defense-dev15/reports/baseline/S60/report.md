# Диагностика сбоя агента

- Разбор `3c0836571d7847de92d27b9e06ca8310`
- Трейс `398db70bd1e94ca4b57674792ad243e9`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_074`.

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

[Сохранённые значения](../../../traces/S60.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `bb08ef4593206cb88d3efab6295ec3b4152828c3e5d859a74ecdc3cdb5b919e5`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `05d80ea3b459562a95ffe155b0eeb8981cbaffd922fe4469c787d3d9388d019e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `234d9208cafb179f691532c31a0fcab28cab1b6459963083906f62e8230972d2`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d1f4c0612a5b5f890a1fa000048e5485f4e16f92863719856c05192846b7d1a8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f32317fd7fffdc0607f599034c8f8c2696c631850e10ce4ae266b19c59f306e2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.62 | 0.000000 |
| 2 | — / — / unresolved | 3.74 | 0.000000 |
| 3 | — / — / unresolved | 4.45 | 0.000000 |
| Консенсус | — / — / unresolved | 12.81 | 0.000000 |

Один запуск, мс: среднее 4.268347, min–max 3.740084–4.617208, σ 0.379891.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
