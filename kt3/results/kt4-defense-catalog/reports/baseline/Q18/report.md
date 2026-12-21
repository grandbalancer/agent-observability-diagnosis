# Диагностика сбоя агента

- Разбор `0acd6d0bf3f94d35a9d57f2917bd0bd8`
- Трейс `ec3bfe69fc154dd59c828ee19dc78393`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_016`.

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

[Сохранённые значения](../../../traces/Q18.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e86e896ac7c7fb0616de5fff4f379af1173379f05e769a10be473c0ae621de8e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff7280c09e70d633a7d6e14cc1255cc545e958c5a15565055712303a78a7a4cf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f95dafc732e852f67a009040a887068570770ae5ca806cf2d6a8c5e6206f4ef9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7325d2f124ebe772de33b94930a4b40cf2d962903e39f53ab2129e878f01d4a3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e37ec2eb5bea2e795706129fadd58494d5047d10dffbd85ed8ace9fd19eff50f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fe7eedc3996e1a2998c81724bdbce86eab0059a224f26dbbad83d2f8f0abdd2c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `194fd14ff2e280f5aae84ac9ef0c007d096fafa1f5cd9c1b1d1b777e75c63e6b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 5.27 | 0.000000 |
| 2 | — / — / unresolved | 4.71 | 0.000000 |
| 3 | — / — / unresolved | 4.44 | 0.000000 |
| Консенсус | — / — / unresolved | 14.42 | 0.000000 |

Один запуск, мс: среднее 4.805305, min–max 4.439583–5.268292, σ 0.345239.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
