# Диагностика сбоя агента

- Разбор `1ae92afb8048487484b5399f4f5bdd73`
- Трейс `f85da4d16b0b4004976d3f1efa805811`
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
| 1 | — / — / unresolved | 1.79 | 0.000000 |
| 2 | — / — / unresolved | 5.24 | 0.000000 |
| 3 | — / — / unresolved | 1.57 | 0.000000 |
| Консенсус | — / — / unresolved | 8.60 | 0.000000 |

Один запуск, мс: среднее 2.865138, min–max 1.568166–5.237416, σ 1.679893.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
