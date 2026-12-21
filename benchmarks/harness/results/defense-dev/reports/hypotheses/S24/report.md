# Диагностика сбоя агента

- Разбор `28395d7bb7084499bb40d585130d74fe`
- Трейс `7c210db56bd34b77955b3108018a4be9`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_033`, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/S24.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `177f555012fa9da50439d6c3c2dde2ca34ff45426ccf98f0cc0a3a2da3ba1885`)
- `session.context` из `/trace/session/context` (SHA-256 `9efbe539237eb055def8ec4fb37c0b46acb23308b33576f3db991e4d2d79c6e1`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `3bcf3825267637513fdf8a90563cd3f66b7595f166b60ab6e9385831fb67b950`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1845.12 | 0.000848 |
| 2 | prompt / build_parse_prompt / probable | 1888.99 | 0.000938 |
| 3 | prompt / build_parse_prompt / probable | 1602.79 | 0.000758 |
| Консенсус | prompt / build_parse_prompt / probable | 5336.89 | 0.002544 |

Один запуск, мс: среднее 1778.963681, min–max 1602.788209–1888.986083, σ 125.855677.

Один запуск, USD: среднее 0.000848, min–max 0.000758–0.000938, σ 0.000073.

[Журнал повторов](../../../predictions.jsonl)
