# Диагностика сбоя агента

- Разбор `99cfe53a3bda4d6780d74becc75d6e50`
- Трейс `ff13399062e0426ba6b67294fddf84ae`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы совпадение по названию и тексту одного файла, документы `doc_029`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S59.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `b225a57f89fc34fff600d95b0cb9129091f242b01705c5bec365f862ff2d8e39`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `1238fe60a57d3e2f0f319b33cdf3b1476895901e1fdfcb20ebdeceb5610206e5`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `10a7ccf7c4bbe6b83c3db3ca0fe801588e513b96b72fcf12fd17c2c01bb86250`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `97032d62a2c7f7c348691acf46b9b6cb47c8fd575ae56b80ee18ed33bedfa0c8`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `96e0d95c97bcd0109f86198b0a5499266893d8a7af845504c6803b4603e9b1ed`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `10a7ccf7c4bbe6b83c3db3ca0fe801588e513b96b72fcf12fd17c2c01bb86250`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 2002.30 | 0.000924 |
| 2 | model / parse_query / confirmed | 1762.01 | 0.000814 |
| 3 | model / parse_query / confirmed | 1666.54 | 0.000804 |
| Консенсус | model / parse_query / confirmed | 5430.86 | 0.002542 |

Один запуск, мс: среднее 1810.285875, min–max 1666.542792–2002.303541, σ 141.260154.

Один запуск, USD: среднее 0.000847, min–max 0.000804–0.000924, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
