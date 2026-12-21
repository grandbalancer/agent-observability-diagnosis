# Диагностика сбоя агента

- Разбор `1f1436467d8149b59299dccbff7d99ef`
- Трейс `7e6fe60f55764d05be17026f798ba8ba`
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

Попыток 6 из 12, 0.030 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_023']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q06.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_023` из `/source_manifest/doc_023` (SHA-256 `5bd2b6af0c070c7f405ae635c772e32f1fe42accdbee11a7f3129a06d3d3b29b`)
- `index:doc_023` из `/index_snapshot/doc_023` (SHA-256 `12efa893d48ff893788a79de9f53f8380c5e308306bf35c5481168ffad5992c6`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `54c0a7b3f839579b20fe784c8a1014d747a7398f65c2aa3c8170d1303fd7d806`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `aa64872d47085847a81d92f158d0f0ebb0a2ec176fc096bf0d2a935b1338d8de`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `bd12fd72c9850394f84c499a7a48e667c045dd2149bac6fc41c3fc103c8469a0`)
- `request.complaint` из `/request/complaint` (SHA-256 `cf6f7bc8596a250f2bb3cef2865fc8f554bd59a8a74da020e9a3165dc21d2bfc`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2addf3d0d25ce63d5179f917858423e5cf16a49208d47243cff3ef9adf32d554`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0ebd873aca32ef9455abb1af54ef8bfe1b0133e26dd2eef1b8b2852dae93219e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1202.93 | 0.000572 |
| 2 | retrieval / search_documents.rank / confirmed | 1709.34 | 0.000812 |
| 3 | retrieval / search_documents.rank / confirmed | 2124.08 | 0.000762 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5036.36 | 0.002146 |

Один запуск, мс: среднее 1678.785820, min–max 1202.933375–2124.082042, σ 376.677562.

Один запуск, USD: среднее 0.000715, min–max 0.000572–0.000812, σ 0.000103.

[Журнал повторов](../../../predictions.jsonl)
