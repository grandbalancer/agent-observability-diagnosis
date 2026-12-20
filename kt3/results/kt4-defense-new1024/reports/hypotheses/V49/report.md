# Диагностика сбоя агента

- Разбор `83ce4acb949a47138c65488d83eae793`
- Трейс `ced049f7ec6d4832bfc4e733623f7ced`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_029`.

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

[Сохранённые значения](../../../traces/V49.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `55fddc6e9b6d99dac20848cd0ac8d0e56a5b18fcfac0a6a81d27dadcb6cd7177`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `cb1b565be03852dd52ddebc3e4f7e6328518b5ffbc50c82278af37ae13c5264b`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `06f36ad140ab25d179346b32f7c83c803763613adcbbab03902a496c046abfc8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 6.06 | 0.000000 |
| 2 | — / — / unresolved | 12.03 | 0.000000 |
| 3 | — / — / unresolved | 6.11 | 0.000000 |
| Консенсус | — / — / unresolved | 24.20 | 0.000000 |

Один запуск, мс: среднее 8.067305, min–max 6.060250–12.031666, σ 2.803300.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
