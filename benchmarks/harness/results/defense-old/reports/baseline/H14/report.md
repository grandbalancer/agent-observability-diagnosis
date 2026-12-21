# Диагностика сбоя агента

- Разбор `40243456d94c45d49fb0997a85cdffdb`
- Трейс `19f66b1ccdb7434ab2dabf5241b68fd2`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_075`.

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

[Сохранённые значения](../../../traces/H14.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a70cc69c4f61d6aa2c7ddd2f882d6bdba6cd5fc0fa0a2ba20017c26fca0e5bc5`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9f4b9e12798d4c8fbc95e09d8226103af4acbde300942bca1fd029a75201b0d9`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `43358d1c911a4995ec060ee543ccd22cda49c8080761b3f3893c921f551e28a7`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `085515f0233e2ba0ec3384c4b35b5fbb8c82996471a997a3821f0f5c68ed58fe`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cf734662d8a0efa6bc3a813bd857903f431a4148609d71bfa45924b41fd2f624`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `e99e291457a84f06d3f01fefad0035592862e33252fd3b8f7f7c405c37a9ea9d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 29.84 | 0.000000 |
| 2 | — / — / unresolved | 28.93 | 0.000000 |
| 3 | — / — / unresolved | 28.77 | 0.000000 |
| Консенсус | — / — / unresolved | 87.53 | 0.000000 |

Один запуск, мс: среднее 29.176736, min–max 28.765584–29.838417, σ 0.472452.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
