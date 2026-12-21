# Диагностика сбоя агента

- Разбор `e5b3fea2aaac402fb2621318600b58e7`
- Трейс `f95c796e801d4801ad78fa7717aa7489`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_013`.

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

[Сохранённые значения](../../../traces/Q08.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `81fb2aec10303d36d9f836f8bf348c3f39133e9fe4019853b361b9511cc4d37c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e5b6a85d22a1b6bb5e9037e92499be37d13e3640bf202edddc4012b8f9e6bf2c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6c83513ca3f1f60056552a78dccf18618db2de1a074b436e6435fa7c3ae9e46b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c72e27662a04e4f4ad98afb11598deefdd2f4b3044bbe1ecaf3c5603e978730a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `86f8462dfb06a4544f86a429883dd1f6906c01836ffc3a0023e15c16bd945c7f`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `03c678273d11401c52e6d484e64911b114f0ea351df6db86a8d6ebe3aafeb21f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 8.93 | 0.000000 |
| 2 | — / — / unresolved | 6.97 | 0.000000 |
| 3 | — / — / unresolved | 6.34 | 0.000000 |
| Консенсус | — / — / unresolved | 22.24 | 0.000000 |

Один запуск, мс: среднее 7.414208, min–max 6.340834–8.930875, σ 1.102863.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
