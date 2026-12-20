# Диагностика сбоя агента

- Разбор `feb01bf54d5b4ccd80d6f40a80d12362`
- Трейс `dcda8ef67086498aa9277edecf33d777`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V47.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d655ba42a6a883224054bd785b1ab34037186ccfd37537c7d07a3945be619f3e`)
- `session.context` из `/trace/session/context` (SHA-256 `bbfcd54e9786da09e18d507055cdd44a2165979ae334c7dcba8f7e55bebf391c`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `89cb1e5c5ff8975e52a8645f2783308d56ac10e031314174a00b5929e38cbe94`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4479bcec3a90e2d0b4d87014eee956cb7a6e72ebca1e9978e019a23489f44499`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `822f80a3d545ee57410ff764fac996e5d87adec23aa3bb37451b26b8a900552f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `535b166e5df68d9786aaa74e28eb89fd508d03ba070b94bcc6346481d617fd3c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `5e1dceb616eb8b56d64d0eae688f759d6381b801fa7e9cdde9b0701aebf6a445`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `365cd8677e4556556a889c81a0903051fa6e5f9dc562af0a9e5b720a30671101`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1897.79 | 0.000892 |
| 2 | prompt / build_parse_prompt / probable | 1653.13 | 0.000762 |
| 3 | prompt / build_parse_prompt / probable | 1619.78 | 0.000822 |
| Консенсус | prompt / build_parse_prompt / probable | 5170.70 | 0.002476 |

Один запуск, мс: среднее 1723.566083, min–max 1619.779458–1897.792958, σ 123.946892.

Один запуск, USD: среднее 0.000825, min–max 0.000762–0.000892, σ 0.000053.

[Журнал повторов](../../../predictions.jsonl)
