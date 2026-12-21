# Диагностика сбоя агента

- Разбор `ef4878006c6a4a178dcff4bbc75a589e`
- Трейс `19796b7cf37c410bb2a767d19afb6e28`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_046`.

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

Попыток 6 из 12, 0.030 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 3/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V30.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `c373df6e9eec0ed119919295caa085b1dc3ab87245a804b26f01a5df055adee2`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `9a056bd44885da9ea03d58c0ec83a3b0207a5d88289cdae99d165e4a19a860e3`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `785c877fd7db7a5bdce148422c1edc13288c854bbdee3baa5e2ebd80c27bcd1e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f37d3eb49866d25b83a5f1677fb2a72bb23ccacdfbda08f999d5a525b27a7b5e`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `1a51d1e207d2a72224639fc49f214da9fddaa28e472b5b387393f33a7cb4dc39`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `785c877fd7db7a5bdce148422c1edc13288c854bbdee3baa5e2ebd80c27bcd1e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1559.87 | 0.000550 |
| 2 | model / parse_query / probable | 1548.91 | 0.000710 |
| 3 | model / parse_query / probable | 1671.19 | 0.000750 |
| Консенсус | model / parse_query / probable | 4779.97 | 0.002010 |

Один запуск, мс: среднее 1593.322000, min–max 1548.906209–1671.185750, σ 55.239756.

Один запуск, USD: среднее 0.000670, min–max 0.000550–0.000750, σ 0.000086.

[Журнал повторов](../../../predictions.jsonl)
