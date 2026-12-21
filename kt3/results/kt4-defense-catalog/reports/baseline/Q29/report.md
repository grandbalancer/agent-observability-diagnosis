# Диагностика сбоя агента

- Разбор `91f7a958ddfb43aba0660f5e189c0e69`
- Трейс `ef0208a72e2b4823857c3e14f1a65d9c`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_059`.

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

[Сохранённые значения](../../../traces/Q29.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `2f4f05ade9152b94da6bfd8c08a1184afd17fe8359fbb8af8107b7c2edd004a1`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `24ea7d0c510aa96efe7a65c66e198d8b60ff63cf76a7c7174f452541c9c8a3c1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `60f02070cfb0e357372c4c75ff3cf17e863164ae76780bc6e1298000d4a9d39e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `404c266c2b722b84380542c3d17288eeca7dc042c5e1a514f05a18caaf029c65`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f163ff9711286a8395c8f27df7a21f3878057355402371dee6329ade0bfdac7a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `799ddf200484ec9837d588b247aa6e1f0daa2d96d16fc1a706a410717a1822f1`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c6bb533f1d89f87fc983ae2fb1ab7f649e06d8797dc2dcec35c64a9386ac7862`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 8.53 | 0.000000 |
| 2 | — / — / unresolved | 8.10 | 0.000000 |
| 3 | — / — / unresolved | 8.01 | 0.000000 |
| Консенсус | — / — / unresolved | 24.64 | 0.000000 |

Один запуск, мс: среднее 8.214458, min–max 8.013000–8.527833, σ 0.224584.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
