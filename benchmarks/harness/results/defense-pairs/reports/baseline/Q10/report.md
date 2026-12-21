# Диагностика сбоя агента

- Разбор `cef265c169e746549baa99efbd7f460e`
- Трейс `b8737127e30a40aaa3bfd0b92833fa63`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q10.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e0973952e20f8f7a8ccf6d94a0c8a0b572ae32b61b6ef77a97983b92b848c018`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6f88c98af2580403fdb0304dc102161ba3ff3abc34a67dfbb61f8def3e876d68`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `44289597c18549e11abf0bd40fdb6d7d6d9e1b294e6dbbb9e6326309f9126fe3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `95dfb5b79891d1db82825f4ae0ef8c34ad92a649e572956dde7b0f5a08e76eb8`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cb8efd86a23bfa494a7f1268d23ad91865e36e4e19296bc30fb16cbe29d1506a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `58210771cb3e9dac8cdb970bbd6e254e71bb13279a2362764a8048b6dfcafda0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6f142c42a8f0faf3bb60c094859624d41d2a7628debb7c282d8e017827d692f2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 2.56 | 0.000000 |
| 2 | — / — / unresolved | 2.09 | 0.000000 |
| 3 | — / — / unresolved | 2.22 | 0.000000 |
| Консенсус | — / — / unresolved | 6.86 | 0.000000 |

Один запуск, мс: среднее 2.288291, min–max 2.092208–2.556625, σ 0.196360.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
