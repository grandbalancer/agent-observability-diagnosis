# Диагностика сбоя агента

- Разбор `bcb2d2bb2f14495faba43b59f66ea6ba`
- Трейс `46d006e565994dd7ae6cf7e921270b33`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `insufficient_data`

Недостающие данные — `generation_io`, `index_snapshot`, `source_access`

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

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

[Сохранённые значения](../../../traces/S36.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `160032c8282be79ee7ff968e75bd20f2c16a1203fd8d41bd5c47160be1a56eb0`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `9b98eaf6988d5dc011d1e6356846b6146ddcfd970beb5e5e858969ac0bb8c353`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `d3945c202409c4834717ddd897cfdfde30231a1738a71ff8e2ae23461d371c97`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.09 | 0.000000 |
| 2 | — / — / unresolved | 0.07 | 0.000000 |
| 3 | — / — / unresolved | 0.07 | 0.000000 |
| Консенсус | — / — / unresolved | 0.22 | 0.000000 |

Один запуск, мс: среднее 0.074306, min–max 0.065500–0.087750, σ 0.009658.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
