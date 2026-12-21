# Диагностика сбоя агента

- Разбор `320afee010274e9991185249e6e49558`
- Трейс `dcda8ef67086498aa9277edecf33d777`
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

[Сохранённые значения](../../../traces/V47.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `1ab849cf60906ceff543434135c21251f49f251ba1525e8d18fb61410efc124c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d655ba42a6a883224054bd785b1ab34037186ccfd37537c7d07a3945be619f3e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4479bcec3a90e2d0b4d87014eee956cb7a6e72ebca1e9978e019a23489f44499`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `822f80a3d545ee57410ff764fac996e5d87adec23aa3bb37451b26b8a900552f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `535b166e5df68d9786aaa74e28eb89fd508d03ba070b94bcc6346481d617fd3c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `5e1dceb616eb8b56d64d0eae688f759d6381b801fa7e9cdde9b0701aebf6a445`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `365cd8677e4556556a889c81a0903051fa6e5f9dc562af0a9e5b720a30671101`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.88 | 0.000000 |
| 2 | — / — / unresolved | 3.70 | 0.000000 |
| 3 | — / — / unresolved | 3.88 | 0.000000 |
| Консенсус | — / — / unresolved | 11.46 | 0.000000 |

Один запуск, мс: среднее 3.819819, min–max 3.702833–3.881083, σ 0.082753.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
