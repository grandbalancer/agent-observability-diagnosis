# Диагностика сбоя агента

- Разбор `88daf4964258465f8cc4661f9fce929b`
- Трейс `d066a6e04c7d4b6ebc16df6c6851ce28`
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

[Сохранённые значения](../../../traces/V13.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5817985bcd80b91910c2728c06af84d477cd10c782eb45931a321766a0a56f8b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e1cfee4ace03276117aff2d83b8d35d4f0d9f67def859e9655a3f138342b4a8b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e692c703b5ceead0259f025f7cbd1770f68462c8eae24cd6ca6dd02cbfa019bc`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `89c187cf4ba24d681deb7d7dbae78b30fa9da9594e5e41e2595582957074f561`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `59dbffc17044838f9145c5df5bb9c4cbf80a3030e50adf84d6044aff3e5f7b47`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fe84d20596bf096d7f8f1853af796996808b7d4db8fa0200a8c66f38da8bb59a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `576379eabb17715b40218d74a8944a1d9c7d6142f6129c4f3ccd378892ed090f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 9.00 | 0.000000 |
| 2 | — / — / unresolved | 7.56 | 0.000000 |
| 3 | — / — / unresolved | 7.39 | 0.000000 |
| Консенсус | — / — / unresolved | 23.94 | 0.000000 |

Один запуск, мс: среднее 7.979375, min–max 7.387166–8.995459, σ 0.721759.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
