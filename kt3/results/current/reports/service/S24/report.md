# Диагностика сбоя агента

- Разбор `1184fa68aa6b48fcbdf816c718069c56`
- Трейс `0babc22606ef49858fe61a8cba136abc`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_033`; фильтры `{'format': 'pdf'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 6 попыток, 0.060 с, 0.00000 USD. Факт — 6 попыток, 0.003 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 3/3 |

Точные подстановки — в журнале, analysis_id `1184fa68aa6b48fcbdf816c718069c56`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S24.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `177f555012fa9da50439d6c3c2dde2ca34ff45426ccf98f0cc0a3a2da3ba1885`)
- `session.context` — `/trace/session/context` (SHA-256 `9efbe539237eb055def8ec4fb37c0b46acb23308b33576f3db991e4d2d79c6e1`)
- `build_parse_prompt.output.context` — `/trace/spans/build_parse_prompt/output/context` (SHA-256 `3bcf3825267637513fdf8a90563cd3f66b7595f166b60ab6e9385831fb67b950`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 5.72 | 0.000000 |
| 2 | prompt / build_parse_prompt / probable | 5.49 | 0.000000 |
| 3 | prompt / build_parse_prompt / probable | 5.64 | 0.000000 |
| Консенсус | prompt / build_parse_prompt / probable | 16.85 | 0.000000 |

Один запуск, мс: среднее 5.617367, min–max 5.489900–5.720300, σ 0.095647.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
