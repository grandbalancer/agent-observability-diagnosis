# Диагностика сбоя агента

- Разбор `573e7a41f81b4fddb6fe4761abf07ecc`
- Трейс `8d2292113cd442daa2a3daa25ec72e13`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S11.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `2ac94decff97ef0806b6eb015ba78ff679815dff2c4dd8fc458f6ee50f886cd2`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d7c26f19af2770d65d276a0a8ddf9596b404c977317d1d4de0c479ce44aa1b37`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fd3997c8a88afbd2fbff24ad57be58789c4ff45e8ec57e39f17510c157c73a0b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `89c187cf4ba24d681deb7d7dbae78b30fa9da9594e5e41e2595582957074f561`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `720cfe785198d02dc87dcf2aa9916bfa60334152c5a33239067218de61d0134e`)

[Журнал повторов](../../../predictions.jsonl)
