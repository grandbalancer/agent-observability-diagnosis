# Диагностика сбоя агента

- Разбор `c8ed2ffa22ca49939d77d7ce7301f5d8`
- Трейс `32549676a3ae4c7e8dc094a218192c09`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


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
| 1 | tool / search_documents / probable | 1912.31 | 0.000904 |
| 2 | tool / search_documents / probable | 1980.15 | 0.000894 |
| 3 | tool / search_documents / probable | 1566.09 | 0.000714 |
| Консенсус | tool / search_documents / probable | 5458.55 | 0.002512 |

Один запуск, мс: среднее 1819.517875, min–max 1566.090042–1980.151209, σ 181.328021.

Один запуск, USD: среднее 0.000837, min–max 0.000714–0.000904, σ 0.000087.

[Журнал повторов](../../../predictions.jsonl)
