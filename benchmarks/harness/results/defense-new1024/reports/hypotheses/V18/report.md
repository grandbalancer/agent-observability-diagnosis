# Диагностика сбоя агента

- Разбор `fea29b42630a490285d24d362012c472`
- Трейс `4c611e17bd1b428b84f92fc80caab429`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/V18.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `4c583f4aec6bb8ae20bc1b640f3c3fe6a61811bb081ab4a766506b736305745b`)
- `parse_query.output.order_by` из `/trace/spans/parse_query/output/order_by` (SHA-256 `a179299be872e7a082e6990005bcc163d839726cd8c30a4d04ca4d8dad4d45bb`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `975ba0f36cc52d90500b4ce1ecbb2abe212e1a3d82d6822da28ad43635a33e67`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a986040ff634f608b68b063870095af824d8a5b0dace17ad4fcdbeec60aa1cb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `9c70909f4350a1e542fceaabb7cb88b25f60f73228f7908042ef8c258e328ccc`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f68caeaa59d3c3f014cb9bc3c4b7402d7c28708ccacf5324b00ba19248c82199`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7cad9c02da7a939bc8f2cd9eb5343c9a3f35c53ddba0032eff859d7d668e752`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c394b017116ee69829018517b61036e17d9a7f80965c774ce5d7c75bdbfeed24`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1960.10 | 0.000878 |
| 2 | model / parse_query / probable | 2857.02 | 0.001168 |
| 3 | model / parse_query / probable | 1613.46 | 0.000778 |
| Консенсус | model / parse_query / probable | 6430.58 | 0.002824 |

Один запуск, мс: среднее 2143.525347, min–max 1613.460875–2857.015458, σ 523.985193.

Один запуск, USD: среднее 0.000941, min–max 0.000778–0.001168, σ 0.000165.

[Журнал повторов](../../../predictions.jsonl)
