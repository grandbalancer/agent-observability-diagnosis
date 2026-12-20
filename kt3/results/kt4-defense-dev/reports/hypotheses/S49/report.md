# Диагностика сбоя агента

- Разбор `34c5cc1dd04042d9bf33de32eca795e2`
- Трейс `1c953c0a234f473b86dc971fd15280b4`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S49.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c2f2a857c2e3243816615d6122b466390a5cd3ecfb3df002566a3d9d708dc89a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `548a830e11ab6ef3756c764b0997f63bae0c9e4fc901c4ba41a4b696959abc4e`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `763f77cb1a19a703e8a8b204f5e5fcae57b6d1c12a355d0a48f5a3867432691e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `37e25f4c71113432b871e093d6d0f269e6adad8a610cd709e8f91aefcd7d880b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8e5f3b528fbede6dee86f571fc92239f98841113754cd4d46ef7cd27ce1790f3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f62c0f4601c3c215c3c7acc7cd3d51518d1a44a84027dcdd5f2ad4d8ba0bdb40`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2165aa6b481842a35bd1b950e52edcfad8acb04571dd3b19253abb3db0ae108b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 1982.45 | 0.000790 |
| 2 | model / compose_answer / probable | 2152.33 | 0.000870 |
| 3 | model / compose_answer / probable | 1533.39 | 0.000570 |
| Консенсус | model / compose_answer / probable | 5668.17 | 0.002230 |

Один запуск, мс: среднее 1889.388958, min–max 1533.386292–2152.328791, σ 261.110414.

Один запуск, USD: среднее 0.000743, min–max 0.000570–0.000870, σ 0.000127.

[Журнал повторов](../../../predictions.jsonl)
