# Диагностика сбоя агента

- Разбор `138a52e71fe246439d1c95efd5660f05`
- Трейс `649f5db48a464f7cb2c3864489da29e5`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Порядок сортировки расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.order_by` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S28.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `8408b6bcd47cd100fee7b3421acab7a116ca26fb7d153f87ccb67ee1365183b5`)
- `parse_query.output.order_by` из `/trace/spans/parse_query/output/order_by` (SHA-256 `a179299be872e7a082e6990005bcc163d839726cd8c30a4d04ca4d8dad4d45bb`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f941f92b7e06a629706fbea1baf8cdc3f79e939e88a4646b4927944b826cec03`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0b3553d7acd671827bf30149aef7c0a5c026bcb20f075cd8f13a4585c853d3a0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `686591e6b6319c884f7489dafe60cd3080058d1f5bcd3302fe498361f4ce2930`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0b42b7b65d7b51da3e1561387be9da202964fb91a3a300e93923770bbf967da1`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `0c74010c56f9da6aeb4b44525075c7f241c4433cfc4b8d469afbcb8b8ca229b5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0289d9fef7bd661df1fa0d2107c3c1aeb62596e9e059f521d13ed3659f779906`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1796.30 | 0.000748 |
| 2 | model / parse_query / probable | 1402.91 | 0.000738 |
| 3 | model / parse_query / probable | 1401.01 | 0.000738 |
| Консенсус | model / parse_query / probable | 4600.22 | 0.002224 |

Один запуск, мс: среднее 1533.407778, min–max 1401.008959–1796.299750, σ 185.894324.

Один запуск, USD: среднее 0.000741, min–max 0.000738–0.000748, σ 0.000005.

[Журнал повторов](../../../predictions.jsonl)
