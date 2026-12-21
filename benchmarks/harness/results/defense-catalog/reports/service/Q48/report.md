# Диагностика сбоя агента

- Разбор `7f5a1f52375047788801a141103ea334`
- Трейс `8892e088010b41c49d0e33a9d6bc5ff2`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы ссылка на позицию в списке и пустая история диалога, действие `clarify`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Пользователь сослался на позицию в списке, но истории нет. Агенту нужно уточнить запрос. `session.query`, `session.context`, `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.019 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q48.json)

- `session.query` из `/trace/session/query` (SHA-256 `03d56e03a4deb12898d1b1b0598188be321179ecb5945be51bb4492af5cfa7cf`)
- `session.context` из `/trace/session/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6d433b5f31470a249838bc09d4ad0eb2992eed065980390c9b85f807d1a68d4`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `87e40059e26e39f17768884af22d4b1c6aea49748c48c7b8ef4fcf3a73f26584`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1223802634348ccc7ef03dfa2cf7b6a9008e44b14a7a379e6278386aa50aaee4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6dccad2637667ca40fc5e9ff58b233486388aceb31def576ccb874a228554d0`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 1263.62 | 0.000580 |
| 2 | model / parse_query / confirmed | 1828.91 | 0.000870 |
| 3 | model / parse_query / confirmed | 1830.41 | 0.000860 |
| Консенсус | model / parse_query / confirmed | 4922.94 | 0.002310 |

Один запуск, мс: среднее 1640.979278, min–max 1263.619292–1830.411959, σ 266.834513.

Один запуск, USD: среднее 0.000770, min–max 0.000580–0.000870, σ 0.000134.

[Журнал повторов](../../../predictions.jsonl)
