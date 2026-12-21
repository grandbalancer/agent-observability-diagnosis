# Диагностика сбоя агента

- Разбор `0b8641abe2b04dd0a40bcb71946b9ac0`
- Трейс `e4b616eaec6848ea99ce9e053f1575ba`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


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
| 1 | prompt / build_parse_prompt / probable | 2374.50 | 0.001148 |
| 2 | prompt / build_parse_prompt / probable | 1976.76 | 0.000988 |
| 3 | prompt / build_parse_prompt / probable | 2363.64 | 0.000968 |
| Консенсус | prompt / build_parse_prompt / probable | 6714.89 | 0.003104 |

Один запуск, мс: среднее 2238.296445, min–max 1976.755000–2374.498125, σ 184.990884.

Один запуск, USD: среднее 0.001035, min–max 0.000968–0.001148, σ 0.000081.

[Журнал повторов](../../../predictions.jsonl)
