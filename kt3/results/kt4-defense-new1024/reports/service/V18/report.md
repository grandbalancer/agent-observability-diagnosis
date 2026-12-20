# Диагностика сбоя агента

- Разбор `374da046d6be45cb89b085748264aa94`
- Трейс `4c611e17bd1b428b84f92fc80caab429`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Порядок сортировки расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.order_by` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.003 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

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
| 1 | model / parse_query / probable | 2156.74 | 0.000808 |
| 2 | model / parse_query / probable | 1845.89 | 0.000748 |
| 3 | model / parse_query / probable | 1882.25 | 0.000858 |
| Консенсус | model / parse_query / probable | 5884.88 | 0.002414 |

Один запуск, мс: среднее 1961.627111, min–max 1845.893459–2156.742292, σ 138.763154.

Один запуск, USD: среднее 0.000805, min–max 0.000748–0.000858, σ 0.000045.

[Журнал повторов](../../../predictions.jsonl)
