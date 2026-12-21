# Диагностика сбоя агента

- Разбор `d265112ad9ec4911ace96c0318665562`
- Трейс `435524ed9ea24d7493439922e989b696`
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
| 1 | — / — / unresolved | 8.78 | 0.000000 |
| 2 | — / — / unresolved | 8.34 | 0.000000 |
| 3 | — / — / unresolved | 7.97 | 0.000000 |
| Консенсус | — / — / unresolved | 25.09 | 0.000000 |

Один запуск, мс: среднее 8.363945, min–max 7.974833–8.778584, σ 0.328626.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
