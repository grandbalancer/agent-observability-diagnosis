# Диагностика сбоя агента

- Разбор `9ac2c61c269442cd9e0b9002d64d5ed5`
- Трейс `a4b6fdd2420e4c7cb551c1eb805fd924`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_001`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. `search_documents.level`, `search_documents.status_message` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S17.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `ec833b19d159ba681e50bda3b3397116bad0053bb383e42149b8ac22a17a580f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5bbba0286338ca7ee10e08a6b4f33e8243482de2065942152222eef6232aa040`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `8f048fb077f3d96cce53e0dd8d549269d8451c234ba2171172db23ef899ffbb6`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `7c302a16d0154c5c18a1d1d1f7dd14467847cf2c0e3d041d23e88718f82b8e72`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c1df7fbe6f7f63413cdf4b86dd1d7bc90f8f9ce28d1edee26c9fc20c24b4dd7b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1281.13 | 0.000560 |
| 2 | tool / search_documents / confirmed | 1736.33 | 0.000840 |
| 3 | tool / search_documents / confirmed | 1783.51 | 0.000810 |
| Консенсус | tool / search_documents / confirmed | 4800.98 | 0.002210 |

Один запуск, мс: среднее 1600.325555, min–max 1281.129625–1783.514708, σ 226.526048.

Один запуск, USD: среднее 0.000737, min–max 0.000560–0.000840, σ 0.000126.

[Журнал повторов](../../../predictions.jsonl)
