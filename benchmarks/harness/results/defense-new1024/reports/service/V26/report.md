# Диагностика сбоя агента

- Разбор `537b6dc2cc9a45f9af7d859d82edb350`
- Трейс `0cb22082233e442d881b91b79289879c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Дополнительные шаги с ошибкой `compose_answer` (needed)

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. `search_documents.level`, `search_documents.status_message` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 15 из 27, 0.063 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 3/3 |
| search_documents, compose_answer | 3 | 3 | 3 | 0/3 |
- Без `search_documents` неверных итогов 3/3, статус подстановки `needed`.
- Без `compose_answer` неверных итогов 3/3, статус подстановки `needed`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V26.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `492bd0204b74443b7d8d36be9d38f139bd23776b1b1762051c15b89705768595`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `5e4897a09224f9965e547fe5f4fc46b8d1ebd9fd837fdfbb6749b7308e096591`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f0907906bb28ae17683c491a371b5feb491d3005de949764ced4b0a6742eb66a`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `c88e1a83a2cb44c0b789abd201e0abe2008eea32d6b92111167abdb417d7c904`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5f9886f176d1cc4763f04de759cc72293caa3a8ef5f38e261d176b7fd02b6e06`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `40ec6edf63704e27e389b3cff3520d5a6082f93798c0d7489fb3739aeb1cd060`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `131efb60690013af88146e98ac6169d0f75b52e6ecd79ee6987f7f29f60bb3ca`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `3e9a6e24386ec0e521a61425f722a4366d30fd722eb5c533965bdeb805895ac7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1409.67 | 0.000644 |
| 2 | tool / search_documents / confirmed | 1421.14 | 0.000644 |
| 3 | tool / search_documents / confirmed | 1301.91 | 0.000644 |
| Консенсус | tool / search_documents / confirmed | 4132.72 | 0.001932 |

Один запуск, мс: среднее 1377.572903, min–max 1301.913625–1421.138750, σ 53.703810.

Один запуск, USD: среднее 0.000644, min–max 0.000644–0.000644, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
