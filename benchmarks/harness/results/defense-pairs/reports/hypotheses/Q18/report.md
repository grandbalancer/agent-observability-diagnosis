# Диагностика сбоя агента

- Разбор `75dec04c72934c9ebc5a34e2ecfb6eb7`
- Трейс `67f5f88096f64bd0a0e88665cc974ab7`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_016`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q18.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fe7eedc3996e1a2998c81724bdbce86eab0059a224f26dbbad83d2f8f0abdd2c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `194fd14ff2e280f5aae84ac9ef0c007d096fafa1f5cd9c1b1d1b777e75c63e6b`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `6af7b98fd9851e7d10d3bdc6cf94da8f579289acd9f9b44a1c9567d650b8d6d4`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff7280c09e70d633a7d6e14cc1255cc545e958c5a15565055712303a78a7a4cf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f95dafc732e852f67a009040a887068570770ae5ca806cf2d6a8c5e6206f4ef9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7325d2f124ebe772de33b94930a4b40cf2d962903e39f53ab2129e878f01d4a3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e37ec2eb5bea2e795706129fadd58494d5047d10dffbd85ed8ace9fd19eff50f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 2030.20 | 0.000970 |
| 2 | model / compose_answer / probable | 1847.66 | 0.000860 |
| 3 | model / compose_answer / probable | 2174.27 | 0.000860 |
| Консенсус | model / compose_answer / probable | 6052.14 | 0.002690 |

Один запуск, мс: среднее 2017.378556, min–max 1847.663792–2174.270709, σ 133.644638.

Один запуск, USD: среднее 0.000897, min–max 0.000860–0.000970, σ 0.000052.

[Журнал повторов](../../../predictions.jsonl)
