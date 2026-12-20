# Диагностика сбоя агента

- Разбор `8324df08d71f4fdba9ee44921db9c367`
- Трейс `d3a987fab5c94eec84d105126a8ca1df`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_063`.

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

[Сохранённые значения](../../../traces/S63.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b9d866390d2801a5ad61471b72647f4ba3d893a67691a23d8afd6ded917ed7ce`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6252998404799da9ec7f33b1a914875defd2562910cb7fc6dd404333df9242fc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `d291721114213bd9b1b62efd005826152ed7a1ac35206ddd6232529ce53459cb`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7f15974f7c62110953538ea8e8eba91d9489dd6e99165353419ad849f418f2a1`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c185b8645def531c9c9c9315e6957058688b6639f72c86f80c3736c485cd5563`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `971b859ad55a008e47088a27e495bfb1f9d9a88eb823b00f68b4177859f8a230`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `054030e92762bcd95d98ede7db8d200461bfeb2db0e1b6adcfba2117c871a9cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.15 | 0.000000 |
| 2 | — / — / unresolved | 2.96 | 0.000000 |
| 3 | — / — / unresolved | 2.71 | 0.000000 |
| Консенсус | — / — / unresolved | 8.83 | 0.000000 |

Один запуск, мс: среднее 2.942403, min–max 2.711667–3.154708, σ 0.181340.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
