# Диагностика сбоя агента

- Разбор `18601803605a48d6a74f13691e7628b7`
- Трейс `f61fdde84dba4114b25e1e2570059a97`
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

[Сохранённые значения](../../../traces/Q24.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `26410e112268e2b2829aaa1e863fbe2037d2e64c5cf09fe88cfc6506fe3b8db6`)
- `parse_query.output.order_by` из `/trace/spans/parse_query/output/order_by` (SHA-256 `a179299be872e7a082e6990005bcc163d839726cd8c30a4d04ca4d8dad4d45bb`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6dc27db33efdf06417cc5fe79d9c12514a8ac1dc18573effc1f76a075b4c2584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6b9c384092c217321c080f9bfa858be4335208884a0e451e0aff05567ac7fc0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8e6aff9678bff66b2f0d150da782e084b3d8cb4bd303a43e81f9965f34da1a46`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e08278209176b51bdfc091e34d9a7f46842b2d9825395e7ad4685b48b7cebf7a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ec8d7194f68ba2cb1383a531fd7916e56a36b31331144d3ebc1d00747aeccb2a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f1f844bbac784535559b88ab78b3b4ff8b65eb946db09299edacfa4892c14fb4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 2277.79 | 0.000996 |
| 2 | model / parse_query / probable | 1908.97 | 0.001006 |
| 3 | model / parse_query / probable | 1660.65 | 0.000846 |
| Консенсус | model / parse_query / probable | 5847.41 | 0.002848 |

Один запуск, мс: среднее 1949.135889, min–max 1660.653167–2277.788750, σ 253.540677.

Один запуск, USD: среднее 0.000949, min–max 0.000846–0.001006, σ 0.000073.

[Журнал повторов](../../../predictions.jsonl)
