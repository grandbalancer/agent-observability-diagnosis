# Диагностика сбоя агента

- Разбор `4123f90e32544255b8395fd6bb92163e`
- Трейс `ec610d6f6ef4436c8d3d80536c2a0f14`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_023` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2026`, `апреля`, `семинар`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_023`, `index:doc_023`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_023']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S22.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_023` из `/source_manifest/doc_023` (SHA-256 `5bd2b6af0c070c7f405ae635c772e32f1fe42accdbee11a7f3129a06d3d3b29b`)
- `index:doc_023` из `/index_snapshot/doc_023` (SHA-256 `95bae196825e9c0df3b49254d42ac56dbfabb19fb61f5ec04660161da0f35321`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `45bb8ffbf7418f04a9d664f2ee6349aeacdafbe1d48072ed28ff98b0c6fd3e10`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `aa64872d47085847a81d92f158d0f0ebb0a2ec176fc096bf0d2a935b1338d8de`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `e7fb1db08343c9d8ad83eebf6d0034ed329089714bc8b63e6ee7647e179f2f9d`)
- `request.complaint` из `/request/complaint` (SHA-256 `d9c76cdc733bf10f7ed8f1c142bb4c3ce12260924fc2d945c68b48970d65a002`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f0a361fe3274aea611df78896f29dcabc44996494d530730dc8d8a874ef8b5b3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0ebd873aca32ef9455abb1af54ef8bfe1b0133e26dd2eef1b8b2852dae93219e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1676.11 | 0.000798 |
| 2 | retrieval / search_documents.rank / confirmed | 1857.21 | 0.000868 |
| 3 | retrieval / search_documents.rank / confirmed | 1817.19 | 0.000768 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5350.52 | 0.002434 |

Один запуск, мс: среднее 1783.505584, min–max 1676.114209–1857.207875, σ 77.674297.

Один запуск, USD: среднее 0.000811, min–max 0.000768–0.000868, σ 0.000042.

[Журнал повторов](../../../predictions.jsonl)
