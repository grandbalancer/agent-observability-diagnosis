# Диагностика сбоя агента

- Разбор `5c4126ba912e459c8dae9841911613dd`
- Трейс `cccd2e2a3d734917b642f1ba8e639bd0`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Не хватает `generation_io`, `git_sha`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | не проверено | Нет данных |
| `parse_query` | не проверено | Нет данных |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | не проверено | Нет данных |
| `compose_answer` | не проверено | Нет данных |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H26.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `389d8d3ce6fd3916271ab51e852b2491be7b2a0a40a0d8477ce388bac2fd3f71`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.28 | 0.000000 |
| 2 | — / — / unresolved | 7.82 | 0.000000 |
| 3 | — / — / unresolved | 3.83 | 0.000000 |
| Консенсус | — / — / unresolved | 15.93 | 0.000000 |

Один запуск, мс: среднее 5.311236, min–max 3.827000–7.824167, σ 1.786616.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
