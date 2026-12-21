# Диагностика сбоя агента

- Разбор `e7d3792268bc4123b28135c961ba715d`
- Трейс `1573418d661b4d438e6a58a28bb709de`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_001`.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. `search_documents.level`, `search_documents.status_message` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S17.json)

- `search_documents.level` — `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` — `/trace/spans/search_documents/status_message` (SHA-256 `ec833b19d159ba681e50bda3b3397116bad0053bb383e42149b8ac22a17a580f`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `5bbba0286338ca7ee10e08a6b4f33e8243482de2065942152222eef6232aa040`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `8f048fb077f3d96cce53e0dd8d549269d8451c234ba2171172db23ef899ffbb6`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `7c302a16d0154c5c18a1d1d1f7dd14467847cf2c0e3d041d23e88718f82b8e72`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `c1df7fbe6f7f63413cdf4b86dd1d7bc90f8f9ce28d1edee26c9fc20c24b4dd7b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1.07 | 0.000000 |
| 2 | tool / search_documents / probable | 0.92 | 0.000000 |
| 3 | tool / search_documents / probable | 0.88 | 0.000000 |
| Консенсус | tool / search_documents / probable | 2.86 | 0.000000 |

Один запуск, мс: среднее 0.954014, min–max 0.876125–1.070167, σ 0.083711.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
