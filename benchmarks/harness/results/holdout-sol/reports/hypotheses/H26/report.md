# Диагностика сбоя агента

- Разбор `c0d10b6e8a9e48da8a691a022c99e2b4`
- Трейс `b4b4b7a086e64b5f80572b03185a009b`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Недостающие данные — `generation_io`, `git_sha`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | не проверено | — |
| `parse_query` | не проверено | — |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | не проверено | — |
| `compose_answer` | не проверено | — |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H26.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `389d8d3ce6fd3916271ab51e852b2491be7b2a0a40a0d8477ce388bac2fd3f71`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.99 | 0.000000 |
| 2 | — / — / unresolved | 1.85 | 0.000000 |
| 3 | — / — / unresolved | 1.81 | 0.000000 |
| Консенсус | — / — / unresolved | 5.65 | 0.000000 |

Один запуск, мс: среднее 1.884681, min–max 1.814875–1.985458, σ 0.073003.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
