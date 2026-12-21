# Диагностика сбоя агента

- Разбор `b9e0ad27a0af4613b984c5d04d377154`
- Трейс `3a99202ccd0e43db8851f85af559c4d0`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы совпадение по названию и тексту одного файла, документы `doc_077`, фильтры `{'source_type': 'url'}`.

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

[Сохранённые значения](../../../traces/Q37.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a39bb957dd15804ea407a5bb578a6b8c717fcaa91db2b82bd4dffc6365e1a9b1`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e9cda45fd15484fe0a65f33a3a5f9ff95ec5ca42d7eab48e4c12e2f2dc78e041`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `bcfe66f89e9874d2898d07d809600b29b48a543ae69e92679f1d9fae842d83b6`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `53d33a5cdd30c96de8c16634ae8be1d22b898739941fcc216592d788cc05909d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `ae28b5b296a1fccb83e109f7332d28307875f19165c98e0a22ae98b222ebf4c5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1112.52 | 0.000564 |
| 2 | tool / search_documents / probable | 1542.85 | 0.000714 |
| 3 | tool / search_documents / probable | 1138.32 | 0.000564 |
| Консенсус | tool / search_documents / probable | 3793.69 | 0.001842 |

Один запуск, мс: среднее 1264.564695, min–max 1112.523042–1542.851959, σ 197.060414.

Один запуск, USD: среднее 0.000614, min–max 0.000564–0.000714, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
