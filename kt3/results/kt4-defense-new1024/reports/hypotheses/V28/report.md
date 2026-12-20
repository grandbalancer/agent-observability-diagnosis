# Диагностика сбоя агента

- Разбор `038674cc9c544872a6d4adfe8364a8b6`
- Трейс `4e94f4b5117c4c0198c35051599357a9`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Не хватает `generation_io`, `source_access`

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

[Сохранённые значения](../../../traces/V28.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `bb4848ba60f45460889ad49fddc138088163eea5a4d3b373bdd14e48cea6307e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `313c7c2b441ca95f811f82e59f074b4ecc0eee84b6c5ba8caa417e3e110e6186`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0c24a08b9f035ab5c7d9b80f55c3bedb31ab6e2a2ed9820822fe7b3c5f9b127f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.20 | 0.000000 |
| 2 | — / — / unresolved | 0.76 | 0.000000 |
| 3 | — / — / unresolved | 0.29 | 0.000000 |
| Консенсус | — / — / unresolved | 1.25 | 0.000000 |

Один запуск, мс: среднее 0.417403, min–max 0.195667–0.763667, σ 0.248041.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
