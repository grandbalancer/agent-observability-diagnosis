# Диагностика сбоя агента

- Разбор `be4c46647d8d47fa8bcc1c39a453629b`
- Трейс `2766ce81c5534b1cad502f6c171f4da8`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.011 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V02.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `302e6773943889a88da7468e60a4ae5084449e50e1b8109db9f97e9dc6a561ed`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4462987214113b424bbabd0cb2192153e845155d3b07817c538b8941bc6a4d59`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `2996eee00d9ba9e8921270f9fbfb585314aad25cd9b2b8b5030106f1f6820513`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `342865ee0a1a2214ebc79f0144353e88cdb78429e0eb609a99fead6fd24899ff`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8924927616370884f3e140c84ba4cf76c9de9ad689825047b3845bee7b3c6d9c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `4047e3178ce482ff52875e68231fb46bc37eae10cb57a6da41e9016dfe222c1f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `1d3e2be21920a676a50391c14aa39922ca9614e9815e680d4b6d382fd98b556f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1989.39 | 0.000890 |
| 2 | model / compose_answer / confirmed | 2026.92 | 0.001000 |
| 3 | model / compose_answer / confirmed | 2088.51 | 0.000960 |
| Консенсус | model / compose_answer / confirmed | 6104.81 | 0.002850 |

Один запуск, мс: среднее 2034.937903, min–max 1989.387250–2088.509125, σ 40.861830.

Один запуск, USD: среднее 0.000950, min–max 0.000890–0.001000, σ 0.000045.

[Журнал повторов](../../../predictions.jsonl)
