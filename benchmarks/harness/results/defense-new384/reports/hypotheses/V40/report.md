# Диагностика сбоя агента

- Разбор `3844153e2895475f9df145d1a2509ca7`
- Трейс `af688bad1cb44203917f38569f6cea0d`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pptx'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.filters`, `build_parse_prompt.output`, `parse_query.input` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V40.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `78541b8fafcf2e0fd0f21d57abbfd3e1a8dabcb3fe1f6d62423e9e8919a60573`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `570c07713ffda03fd7a83fc54cc04538c01549ddee91db87d2b247160a12d519`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `4e74c069ceb5a93504106faa398510522221f0b9982e2dc167f6b9dae6f0bdb4`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `4e74c069ceb5a93504106faa398510522221f0b9982e2dc167f6b9dae6f0bdb4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `61482fd17d9876f5a287a79f3d5138df0a398b7fa7fea4476f741a0772d4ec3b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `002404351f6ebb4de87284196fd95ddce896906ef2f68e79bfe99b55110a8c67`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e5b83f55ee14e48ec12413a33388d493aeeaa7a5b728123509499dfe6e6476b5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `37f251997743b0efb9cd65b546f31b983cd9f2009f1d6ca34ef05c280bfefa25`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `50abd1ceceb1bb05244ea1659e837e1039690404face36197349c3672e8a6434`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1825.11 | 0.000900 |
| 2 | model / parse_query / probable | 1752.31 | 0.000850 |
| 3 | model / parse_query / probable | 2007.88 | 0.000900 |
| Консенсус | model / parse_query / probable | 5585.30 | 0.002650 |

Один запуск, мс: среднее 1861.767222, min–max 1752.313208–2007.882459, σ 107.507967.

Один запуск, USD: среднее 0.000883, min–max 0.000850–0.000900, σ 0.000024.

[Журнал повторов](../../../predictions.jsonl)
