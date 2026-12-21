# Диагностика сбоя агента

- Разбор `636f2910e3504e7f90ecd84ec1477142`
- Трейс `4fb9a9c689234921bc30e4292aad003d`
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

[Сохранённые значения](../../../traces/Q21.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ab41d6af54f389765375ac16d75bb062f14481aa74236200a4f0480102cf0246`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `28eec5f583688f412056076b3e9d5d4195e7f4981a102e085dfb09ba89a48659`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9c2c063151b9860ccd3bed7c8d4632a62560883be2e247f064e2f6a9c716c837`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `97816bc5adf4348af20d8792ca3f9b2aacfc8a8167be408f98df852625213b9b`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c91307989dff15bd82fd62a429148fdca12794083716f36caf3021566c796d76`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c2e662f0172f1326e4e2d939a2c8528c8a9fc47ab80ca4236823ac39f11c8e9e`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `83bb9ffa6c6879d2db82255bde1f2e364dd7d1a60bdee7cfb3b6987df268de3f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 19.41 | 0.000000 |
| 2 | — / — / unresolved | 19.07 | 0.000000 |
| 3 | — / — / unresolved | 19.97 | 0.000000 |
| Консенсус | — / — / unresolved | 58.45 | 0.000000 |

Один запуск, мс: среднее 19.482431, min–max 19.066375–19.974959, σ 0.374849.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
