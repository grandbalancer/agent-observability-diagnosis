# Диагностика сбоя агента

- Разбор `edea1ed8c1ea4f1688a60f06fd36ae0b`
- Трейс `49296454386d44cba734c9b4b0812fd7`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы позиция документа в предыдущей выдаче и выбор агента, действие `search`, документы `doc_012`.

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

[Сохранённые значения](../../../traces/Q22.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5a4b96f742d8d393f1be0171c1ed315a08b041e23f57e55f67629444fe3c5dfe`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ade237d09bf23a06341614213ff404dee1bf6c0f85fe68edaec892dcbde32862`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b7ea48aaab340c64f96e7aeb6887108d7e428a122397552a7b3ac4f1a15c515d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a3e41618490d72e1e81f619119b0303175889533dc2fa0276eb011f3f506420a`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `748a6a82d4b8dd57252326770507ccb9c5c46ee5c8b6bdcea35d74263fc25cd8`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `bffb61166564bb5bde8a3ba046de83cd04bca007159c27dd3a07207124772f10`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a4f381ca7bf5ef7870348c6ae0bb93126706832cf9158505dc183b0347121163`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 15.09 | 0.000000 |
| 2 | — / — / unresolved | 11.90 | 0.000000 |
| 3 | — / — / unresolved | 12.52 | 0.000000 |
| Консенсус | — / — / unresolved | 39.51 | 0.000000 |

Один запуск, мс: среднее 13.168944, min–max 11.901833–15.089500, σ 1.380953.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
