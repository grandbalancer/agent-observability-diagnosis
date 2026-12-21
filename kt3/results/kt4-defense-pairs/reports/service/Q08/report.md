# Диагностика сбоя агента

- Разбор `339736db3c5c4ce89141cacfc544751c`
- Трейс `f95c796e801d4801ad78fa7717aa7489`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_013`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Фрагмент выдачи не встретился ни на одной странице указанного документа. `doc_013` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c205d0a60090`, нет совпадений на 96 стр.. `search_documents.output.results[doc_013].snippet`, `source:doc_013`, `source:doc_013.excerpt`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.013 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q08.json)

- `search_documents.output.results[doc_013].snippet` из `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `71b899daa285020a5d959c45e835b8cdd0fa1d09d5b28ac395c43bfe86c4497e`)
- `source:doc_013` из `/source_manifest/doc_013` (SHA-256 `70d0e5052274fb6116c058a8952eb96690ffed5aac7d3d8c1221e5c64d72a511`)
- `source:doc_013.excerpt` из `/source_manifest/doc_013/excerpt` (SHA-256 `c12636e0f5aa122b30735e0bb1bd94746a3c01ffd65d5f3f9283b467a19131b9`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `81fb2aec10303d36d9f836f8bf348c3f39133e9fe4019853b361b9511cc4d37c`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e5b6a85d22a1b6bb5e9037e92499be37d13e3640bf202edddc4012b8f9e6bf2c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6c83513ca3f1f60056552a78dccf18618db2de1a074b436e6435fa7c3ae9e46b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c72e27662a04e4f4ad98afb11598deefdd2f4b3044bbe1ecaf3c5603e978730a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `86f8462dfb06a4544f86a429883dd1f6906c01836ffc3a0023e15c16bd945c7f`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `03c678273d11401c52e6d484e64911b114f0ea351df6db86a8d6ebe3aafeb21f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 3486.96 | 0.000790 |
| 2 | tool / search_documents / confirmed | 2466.13 | 0.000760 |
| 3 | tool / search_documents / confirmed | 2635.40 | 0.000850 |
| Консенсус | tool / search_documents / confirmed | 8588.49 | 0.002400 |

Один запуск, мс: среднее 2862.829569, min–max 2466.129125–3486.961750, σ 446.705502.

Один запуск, USD: среднее 0.000800, min–max 0.000760–0.000850, σ 0.000037.

[Журнал повторов](../../../predictions.jsonl)
