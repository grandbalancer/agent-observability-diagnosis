# Диагностика сбоя агента

- Разбор `a846727e5bb24e5e82e07b73fcbe4c60`
- Трейс `4d0189aba003493a9e4e9aaa11b2fe1b`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.016 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H09.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `8414cc9cf08aadd86fb41a0616b878bb8a114778db73016c3d3efdfcac7990a9`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `9a056bd44885da9ea03d58c0ec83a3b0207a5d88289cdae99d165e4a19a860e3`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `1942ea7074fa5ba003aa98b153825588eb5aa77ac394109a83d9a7583d997620`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5c5177c2cbaff85bf20b18825cd6e5aabbdfc6ad07136fc3c42035944787c3bf`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `10da04ccf7fc618e510eed5bf8f030cc08a697dd92d3d47719f87e3f65048dcb`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `1942ea7074fa5ba003aa98b153825588eb5aa77ac394109a83d9a7583d997620`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1650.22 | 0.000752 |
| 2 | model / parse_query / probable | 2184.31 | 0.000892 |
| 3 | model / parse_query / probable | 1699.37 | 0.000852 |
| Консенсус | model / parse_query / probable | 5533.90 | 0.002496 |

Один запуск, мс: среднее 1844.632986, min–max 1650.218042–2184.312834, σ 241.026597.

Один запуск, USD: среднее 0.000832, min–max 0.000752–0.000892, σ 0.000059.

[Журнал повторов](../../../predictions.jsonl)
