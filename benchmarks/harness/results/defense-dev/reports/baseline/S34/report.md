# Диагностика сбоя агента

- Разбор `16cd2d132a624096885d5d3bcb390762`
- Трейс `12bcb4e09a374c38ae75e70e94465fe2`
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

[Сохранённые значения](../../../traces/S34.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5773e5cb158a413b90a17e33a37c6967900bd776ea3781b74166a534b794b443`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e336b4ec6e9ef5634b59e8b0f02eb9048e13acba68abaa0e927689672d15576f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `bc10bad1dec1e2b8d7a4e3ad1b1e7009f2e4da13d678d5922d2665a135ed8ba3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e37fc358a08f9b0273ec14e8f2a8c49ea9fee9f3c0f51ec13aed3a720459fc58`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `5f535e5e93ad76b75193979356b5c3efd42f07e65d02753e64b6fac753b9ee33`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c40bce7e1b49f46e4a6c9894f66614bb8eca21ba6ad172a84f19d61c51285bd7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.28 | 0.000000 |
| 2 | — / — / unresolved | 3.76 | 0.000000 |
| 3 | — / — / unresolved | 3.77 | 0.000000 |
| Консенсус | — / — / unresolved | 11.81 | 0.000000 |

Один запуск, мс: среднее 3.937222, min–max 3.760208–4.280459, σ 0.242745.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
