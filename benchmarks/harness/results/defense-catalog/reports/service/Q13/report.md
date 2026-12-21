# Диагностика сбоя агента

- Разбор `8d5df8505a384365af1302c7135b0742`
- Трейс `6216853a568d445bb550f2c12a7387dc`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_046`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.013 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q13.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `eb008afdb35391be881317d6bb6bab1e50426ab7b945fd3d777cdcf3971f948b`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `9a056bd44885da9ea03d58c0ec83a3b0207a5d88289cdae99d165e4a19a860e3`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `c3aa2d1bf91dea0a81759324844c9383c8f32cbd849ed83e992268c06242be08`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `124f8ae72e7783a9d10fffa4c617faba06e6e3125c2710b12a891f9b00f29416`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `92bf2eddee2ae3c2474a86d7f5a8e13037a83e60b03384617ceb4093222e5168`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c3aa2d1bf91dea0a81759324844c9383c8f32cbd849ed83e992268c06242be08`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 2100.67 | 0.000812 |
| 2 | model / parse_query / confirmed | 1749.76 | 0.000802 |
| 3 | model / parse_query / confirmed | 1539.84 | 0.000782 |
| Консенсус | model / parse_query / confirmed | 5390.26 | 0.002396 |

Один запуск, мс: среднее 1796.754375, min–max 1539.842167–2100.665000, σ 231.354275.

Один запуск, USD: среднее 0.000799, min–max 0.000782–0.000812, σ 0.000012.

[Журнал повторов](../../../predictions.jsonl)
