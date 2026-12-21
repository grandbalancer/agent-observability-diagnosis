# Диагностика сбоя агента

- Разбор `d2957a01270445f790df63bf64b7fbfc`
- Трейс `97c5f1b6022c4b65b8da297379393228`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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

[Сохранённые значения](../../../traces/V14.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b7f0a36065d40ef77a2ccf492fd0207960cc89a9f3f5b6b4b4487e0a7d64c785`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `863420411d91244041a8762a6a47544bd8176277029bc8a348fc02dde409d70d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2c375c7fdbdbc062acc12f981dbf8d9efc2412f8c5e38182dbe170d552cf2ba9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `584f9bd35526cc1f91c5c321a35363823c50c741a1c59dfb731ad8d9a12d7fc5`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `d9e4b30682cec0c0ed1bf870d546aa01400393a12ee9e1b79c61615c099af0ce`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d32b4c3f3d62d5229000d900ee3b2cf1a280efe9e01d899c29ff2837f570f2c0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2cc8261730cf01752553ec559b71aff66ac710f3dcb642227b72c1e514b2ec9d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.38 | 0.000000 |
| 2 | — / — / unresolved | 4.16 | 0.000000 |
| 3 | — / — / unresolved | 4.48 | 0.000000 |
| Консенсус | — / — / unresolved | 13.02 | 0.000000 |

Один запуск, мс: среднее 4.339361, min–max 4.157084–4.483875, σ 0.136058.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
