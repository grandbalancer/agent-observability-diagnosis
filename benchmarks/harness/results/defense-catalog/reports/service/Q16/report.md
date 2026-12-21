# Диагностика сбоя агента

- Разбор `ed099cdb8eb04d84940b13646e74a434`
- Трейс `e4b616eaec6848ea99ce9e053f1575ba`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.002 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q16.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `78d89428af2d7ead903068da9f8301bff9f138221312cbee2709b067b70c0f8e`)
- `session.context` из `/trace/session/context` (SHA-256 `1d42dac87285193ac0ff3d5f4c7552d03962dc95de6166167cb9d185c2675a39`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `6b0cc2e00f1d2871694c9a61c0f748e43b877ecf585c8865ccea80fd2035d5ab`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2454.78 | 0.001058 |
| 2 | prompt / build_parse_prompt / probable | 2299.25 | 0.001138 |
| 3 | prompt / build_parse_prompt / probable | 2517.75 | 0.001048 |
| Консенсус | prompt / build_parse_prompt / probable | 7271.78 | 0.003244 |

Один запуск, мс: среднее 2423.927209, min–max 2299.247167–2517.754125, σ 91.834123.

Один запуск, USD: среднее 0.001081, min–max 0.001048–0.001138, σ 0.000040.

[Журнал повторов](../../../predictions.jsonl)
