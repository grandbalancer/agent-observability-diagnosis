# Диагностика сбоя агента

- Разбор `d39069930b9e46798f85420d5332ae9f`
- Трейс `3f176c29ebb04f2593c1966894f05fc7`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pptx'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q20.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `0a363989229fa94518db3be9e48a694c21726dc91878582134fe6de42c34ec87`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd5790baa4843c19c4d3d262176ad8b10d75b827d1912d310b8b8b4dedd65fca`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ce060866cb19285a6107007913d7eab6652b27172542858648b51f49dbc85d5b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `30378267b530a2f6fd1bfc69f8fef4694c0908f6d28c493236ef6b0e639bf79d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9df7757386478e16384bf854dbbaeab81d9a0c85140e0ed5dbbc5b796bf731a4`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `0244efb749bbe0a2c1228888c421e4c1d9347a8baf84a432bdb34c4a679e7030`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `09143b62a17bb293a9d972ed9d0d6225f0462db53b894d0df656cb64d3df5dcb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 10.81 | 0.000000 |
| 2 | — / — / unresolved | 10.69 | 0.000000 |
| 3 | — / — / unresolved | 10.81 | 0.000000 |
| Консенсус | — / — / unresolved | 32.30 | 0.000000 |

Один запуск, мс: среднее 10.768236, min–max 10.689542–10.808500, σ 0.055650.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
