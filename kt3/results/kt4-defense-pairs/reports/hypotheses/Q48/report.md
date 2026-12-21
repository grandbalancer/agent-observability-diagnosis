# Диагностика сбоя агента

- Разбор `2509c81b88344979a26f042f4e21d2ba`
- Трейс `af4389bc575d4bd4bf6ebd6aa662c42a`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `clarify`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q48.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `87e40059e26e39f17768884af22d4b1c6aea49748c48c7b8ef4fcf3a73f26584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6d433b5f31470a249838bc09d4ad0eb2992eed065980390c9b85f807d1a68d4`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1223802634348ccc7ef03dfa2cf7b6a9008e44b14a7a379e6278386aa50aaee4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6dccad2637667ca40fc5e9ff58b233486388aceb31def576ccb874a228554d0`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 7526.49 | 0.010294 |
| 2 | model / parse_query / probable | 8236.39 | 0.010694 |
| 3 | none / — / probable | 3163.26 | 0.008140 |
| Консенсус | model / parse_query / probable | 18926.14 | 0.029128 |

Один запуск, мс: среднее 6308.713570, min–max 3163.260709–8236.392750, σ 2242.973730.

Один запуск, USD: среднее 0.009709, min–max 0.008140–0.010694, σ 0.001122.

[Журнал повторов](../../../predictions.jsonl)
