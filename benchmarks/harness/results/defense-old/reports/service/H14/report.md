# Диагностика сбоя агента

- Разбор `81c652f516a04bceaa21130cf7645a4a`
- Трейс `19f66b1ccdb7434ab2dabf5241b68fd2`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_075`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Фрагмент выдачи не встретился ни на одной странице указанного документа. `doc_075` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `srd`. Фрагмент `c205d0a60090`, нет совпадений на 364 стр.. `search_documents.output.results[doc_075].snippet`, `source:doc_075`, `source:doc_075.excerpt`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.015 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H14.json)

- `search_documents.output.results[doc_075].snippet` из `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `71b899daa285020a5d959c45e835b8cdd0fa1d09d5b28ac395c43bfe86c4497e`)
- `source:doc_075` из `/source_manifest/doc_075` (SHA-256 `848ce61ec5b8e2a5513b5b72cd18142a5dea32de4b2d7cb677ff90e4dab9a41c`)
- `source:doc_075.excerpt` из `/source_manifest/doc_075/excerpt` (SHA-256 `df8114ee10615b92673fd6c33e8120893e51555a25b01e9a9da84c35081d5ea1`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a70cc69c4f61d6aa2c7ddd2f882d6bdba6cd5fc0fa0a2ba20017c26fca0e5bc5`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9f4b9e12798d4c8fbc95e09d8226103af4acbde300942bca1fd029a75201b0d9`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `43358d1c911a4995ec060ee543ccd22cda49c8080761b3f3893c921f551e28a7`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `085515f0233e2ba0ec3384c4b35b5fbb8c82996471a997a3821f0f5c68ed58fe`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cf734662d8a0efa6bc3a813bd857903f431a4148609d71bfa45924b41fd2f624`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `e99e291457a84f06d3f01fefad0035592862e33252fd3b8f7f7c405c37a9ea9d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1794.14 | 0.000750 |
| 2 | tool / search_documents / confirmed | 1318.88 | 0.000550 |
| 3 | tool / search_documents / confirmed | 1373.83 | 0.000550 |
| Консенсус | tool / search_documents / confirmed | 4486.85 | 0.001850 |

Один запуск, мс: среднее 1495.618083, min–max 1318.881958–1794.138792, σ 212.274788.

Один запуск, USD: среднее 0.000617, min–max 0.000550–0.000750, σ 0.000094.

[Журнал повторов](../../../predictions.jsonl)
