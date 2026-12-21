# Диагностика сбоя агента

- Разбор `3f1c526cc0594acf8fa913171ae55939`
- Трейс `c4eccb40049a42d0b80cdb1601679155`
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

Попыток 3 из 12, 0.003 с, 0.00000 USD.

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
| 1 | prompt / build_parse_prompt / probable | 2191.69 | 0.001038 |
| 2 | prompt / build_parse_prompt / probable | 2373.22 | 0.001168 |
| 3 | prompt / build_parse_prompt / probable | 2297.89 | 0.001118 |
| Консенсус | prompt / build_parse_prompt / probable | 6862.80 | 0.003324 |

Один запуск, мс: среднее 2287.598764, min–max 2191.686250–2373.219834, σ 74.467200.

Один запуск, USD: среднее 0.001108, min–max 0.001038–0.001168, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
