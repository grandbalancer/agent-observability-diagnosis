# Диагностика сбоя агента

- Разбор `c388d48938a44f1c9ed5c1f2edb4f48b`
- Трейс `9a1d41b88183493a8b816b0aa14e0844`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_077`, фильтры `{'source_type': 'url'}`.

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
| 1 | tool / search_documents / probable | 1979.55 | 0.000954 |
| 2 | tool / search_documents / probable | 2124.45 | 0.000904 |
| 3 | tool / search_documents / probable | 2529.14 | 0.000864 |
| Консенсус | tool / search_documents / probable | 6633.15 | 0.002722 |

Один запуск, мс: среднее 2211.050209, min–max 1979.553959–2529.142125, σ 232.573852.

Один запуск, USD: среднее 0.000907, min–max 0.000864–0.000954, σ 0.000037.

[Журнал повторов](../../../predictions.jsonl)
