# Диагностика сбоя агента

- Разбор `e7d14bbc1da846728dc7deac667bf53b`
- Трейс `116850bfaace4d5582271f8800ff4193`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.015 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V43.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `18be35c71d6bba07277c2ff358a0cd1120e48becccc19a6971c872a223f9a006`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff22039d866bc0d090f5133d8365c716cd4896ccf5c846c2f90f6082ee3c0206`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `64631d3ea7ae8c39192d864e8a1fd1f298c7281074f3500accb71dfbc728d726`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `89714e1eceaedb7c0a1669d2ed3fa9f8f88177044bd642b2adf1268da4bfbe81`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f54b6b6a11703668a9e5c2eb67a5d3c3631f5ecb5e29aee677e3e6cf7708f0b3`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1720.74 | 0.000734 |
| 2 | tool / search_documents / confirmed | 1685.55 | 0.000734 |
| 3 | tool / search_documents / confirmed | 1743.28 | 0.000744 |
| Консенсус | tool / search_documents / confirmed | 5149.57 | 0.002212 |

Один запуск, мс: среднее 1716.522556, min–max 1685.547208–1743.276417, σ 23.756138.

Один запуск, USD: среднее 0.000737, min–max 0.000734–0.000744, σ 0.000005.

[Журнал повторов](../../../predictions.jsonl)
