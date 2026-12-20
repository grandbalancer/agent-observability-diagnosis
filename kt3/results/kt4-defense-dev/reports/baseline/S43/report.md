# Диагностика сбоя агента

- Разбор `9ddf4983eee1423ea59c7f443697b2e8`
- Трейс `53884d492c704da8ac060a19321ec468`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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

[Сохранённые значения](../../../traces/S43.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `2fbde30bb6cbcd9eac4d807bf996ffd010eb9ed585fc75c4223a9144748e4af9`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9a135d2bd0141b55e45e664c5570733b57ce8865ea2c0b797c1498cdd410684b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `62b401af9d6851e27fae480df9d4f15ed2ad7707363b22f8f67c4ee380d60bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `aebd9efcd9e7fc05db9449e8c3f5b3f4621ffe392495896ab353a542b5baab22`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `235dcc17ff04a09cda31f01a2b9fbdd39b45189985b89fb5cf3f140d864a9899`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `06f8b650f300b3e9614c0fda655ff19e9ec1613b5b7d8225a8fef578be880aa5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `5d759489bd35316994f3145b6280bf2df587ba347586a0e40ec9db3a04797eee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 6.90 | 0.000000 |
| 2 | — / — / unresolved | 5.73 | 0.000000 |
| 3 | — / — / unresolved | 5.22 | 0.000000 |
| Консенсус | — / — / unresolved | 17.85 | 0.000000 |

Один запуск, мс: среднее 5.950125, min–max 5.218167–6.900083, σ 0.703730.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
