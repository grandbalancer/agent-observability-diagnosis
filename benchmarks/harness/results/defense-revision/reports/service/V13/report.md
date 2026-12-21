# Диагностика сбоя агента

- Разбор `a6d35a743169476f8ac125522c46639d`
- Трейс `24b94c7551b74f388a5b8ab5a43e2cbc`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_052` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `hdfs`, `yarn`, `поверх`. Фрагмент `b91d9a36416a`, страница 1. `search_documents.output.results[doc_052].source`, `source:doc_052`, `source:doc_052.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.016 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V13.json)

- `search_documents.output.results[doc_052].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `ace1563c946e78d2d56bc2a7c54da85c30cf532c1536ce4aa93a4c3ee409ade7`)
- `source:doc_052` из `/source_manifest/doc_052` (SHA-256 `985cb7a166d44fddc93c8e6f65c1fe305b81aefaee7c95ea878937447f980917`)
- `source:doc_052.path` из `/source_manifest/doc_052/path` (SHA-256 `3abc086cef10511266d84147e8b58ae4871933a36f55c53919bb7170bff183ce`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5817985bcd80b91910c2728c06af84d477cd10c782eb45931a321766a0a56f8b`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e1cfee4ace03276117aff2d83b8d35d4f0d9f67def859e9655a3f138342b4a8b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e692c703b5ceead0259f025f7cbd1770f68462c8eae24cd6ca6dd02cbfa019bc`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `89c187cf4ba24d681deb7d7dbae78b30fa9da9594e5e41e2595582957074f561`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `59dbffc17044838f9145c5df5bb9c4cbf80a3030e50adf84d6044aff3e5f7b47`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fe84d20596bf096d7f8f1853af796996808b7d4db8fa0200a8c66f38da8bb59a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `576379eabb17715b40218d74a8944a1d9c7d6142f6129c4f3ccd378892ed090f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1281.32 | 0.000548 |
| 2 | tool / search_documents / confirmed | 1703.44 | 0.000728 |
| 3 | tool / search_documents / confirmed | 1849.14 | 0.000728 |
| Консенсус | tool / search_documents / confirmed | 4833.90 | 0.002004 |

Один запуск, мс: среднее 1611.299028, min–max 1281.324333–1849.136292, σ 240.789791.

Один запуск, USD: среднее 0.000668, min–max 0.000548–0.000728, σ 0.000085.

[Журнал повторов](../../../predictions.jsonl)
