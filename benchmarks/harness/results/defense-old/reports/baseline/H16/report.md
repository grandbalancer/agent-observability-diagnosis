# Диагностика сбоя агента

- Разбор `d4841f9d7f814700aff58468a56f2fa4`
- Трейс `002973f5e4a9455ebf3d98ff25b9d5b5`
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

[Сохранённые значения](../../../traces/H16.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b1c695b6038a6c0bf0b08d33048051c9b26d30e1c3b19a9214f20c5875f553e1`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd7bd165087a280e07e9d24c88a609ef089b7da2f6b139c46b658a7c2aa63d84`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `62888fdf7cef3475b89c473b2372c4130ec982cc72a149e1939f1305b49823cf`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a527b375ef2536a2581c69566034ed7731eed2560c17f6e479e2fd4203afb12f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2da664867b028a5def4b81aca4ebdd5139cc7aebdf760533f8fcd1fa03417201`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1bb4f4334381bcb47f5c26514cbd03896997970462ff04e39dc39d0fe7150118`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9a71ae33ca1b7f53058917da390a2135795e74b6d50559625b4c9bc0ffa4ec78`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 13.68 | 0.000000 |
| 2 | — / — / unresolved | 10.76 | 0.000000 |
| 3 | — / — / unresolved | 10.89 | 0.000000 |
| Консенсус | — / — / unresolved | 35.33 | 0.000000 |

Один запуск, мс: среднее 11.776180, min–max 10.757875–13.678458, σ 1.346231.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
