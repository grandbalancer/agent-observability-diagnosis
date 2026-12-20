# Диагностика сбоя агента

- Разбор `1234a396cf3d41d8a21cac7893c337e8`
- Трейс `241b4f12149b4e289775d67fc21f7014`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы совпадение по названию и тексту одного файла, документы `doc_052`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S11.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `2ac94decff97ef0806b6eb015ba78ff679815dff2c4dd8fc458f6ee50f886cd2`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `9886f5ec41279df98575ec57c872a86d11efb4c5db0cfcb82642d2a30c4ab795`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d7c26f19af2770d65d276a0a8ddf9596b404c977317d1d4de0c479ce44aa1b37`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fd3997c8a88afbd2fbff24ad57be58789c4ff45e8ec57e39f17510c157c73a0b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `89c187cf4ba24d681deb7d7dbae78b30fa9da9594e5e41e2595582957074f561`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `720cfe785198d02dc87dcf2aa9916bfa60334152c5a33239067218de61d0134e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1402.40 | 0.000556 |
| 2 | model / compose_answer / confirmed | 1673.13 | 0.000756 |
| 3 | model / compose_answer / confirmed | 2081.63 | 0.000926 |
| Консенсус | model / compose_answer / confirmed | 5157.17 | 0.002238 |

Один запуск, мс: среднее 1719.056125, min–max 1402.399125–2081.634458, σ 279.191375.

Один запуск, USD: среднее 0.000746, min–max 0.000556–0.000926, σ 0.000151.

[Журнал повторов](../../../predictions.jsonl)
