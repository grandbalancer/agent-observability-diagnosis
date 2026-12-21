# Диагностика сбоя агента

- Разбор `a88090b1a04d46f194c9b18b82178e77`
- Трейс `2de9d90a5a09452fa18aa7a2296808fc`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_008` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2023`, `дата`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_008`, `index:doc_008`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.022 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_008']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V39.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_008` из `/source_manifest/doc_008` (SHA-256 `4eae06e2e7ce445d1c81feb0494ae73a6902c445697032acb2849c95011b9bec`)
- `index:doc_008` из `/index_snapshot/doc_008` (SHA-256 `c5cc825c786b23321e81450409c71860c84b8cf0e22b7216cda9749d35a7fdd9`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `54c0a7b3f839579b20fe784c8a1014d747a7398f65c2aa3c8170d1303fd7d806`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `83801ec3be3ac7c1df60f0bc1a61e2a2038643d83b824b034df3f933d7759a23`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `c865fa90e24aac09e7206543b8008b0e1e2fbf6641e18b14dab0edcaaf4abc90`)
- `request.complaint` из `/request/complaint` (SHA-256 `70f62114f1d2f8e7d75a00b5f4ce350a50bbf72a3b41f4efb147bbd82aa85a15`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `20992672829308416b5eb8cc20a277286c01057ec09e4e9131f1b1a7724663d6`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `829812010f32df030f286f33c46a7d4df14d04a6c81b04eb990051a4d55855eb`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1626.11 | 0.000748 |
| 2 | retrieval / search_documents.rank / confirmed | 1197.74 | 0.000558 |
| 3 | retrieval / search_documents.rank / confirmed | 1584.93 | 0.000748 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4408.79 | 0.002054 |

Один запуск, мс: среднее 1469.596208, min–max 1197.740625–1626.114000, σ 192.964663.

Один запуск, USD: среднее 0.000685, min–max 0.000558–0.000748, σ 0.000090.

[Журнал повторов](../../../predictions.jsonl)
