# Диагностика сбоя агента

- Разбор `5c388a3dcd054b5099dbaa8bd0934d40`
- Трейс `921dc212a55b4686b30fbafb5421e3ec`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_011` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2022`, `апреля`, `вариант`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_011`, `index:doc_011`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.023 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_011']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H03.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_011` из `/source_manifest/doc_011` (SHA-256 `296ee0f798c7156acf87081d4e7cb45aefc60ab3c46aece2258d68339e76edc0`)
- `index:doc_011` из `/index_snapshot/doc_011` (SHA-256 `0fcb2ffcdb72d5b523779fd3826aae442754ba0d40236789598218b9deacc177`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `54c0a7b3f839579b20fe784c8a1014d747a7398f65c2aa3c8170d1303fd7d806`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `4ed3e7494da906ba4999dc14c87c79d9b480332268bfa676977a6862540ae3c4`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `73f8ca81ae3077af0fc2b429ccfa584ed63e822c3119c34f739e094fbc083d52`)
- `request.complaint` из `/request/complaint` (SHA-256 `554ce39a2b07a773c47db44e02c71d9cb7ea38850742b2716f21274c5c3e70d6`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c59d116f50bcf76699bbabbb7cb6822abd475dfd433623feeb02b9d22c8c673c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a5a45e88218f91304491abc4c566ac837ce06dbfeac43f0093c87c10b419333d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1988.79 | 0.000890 |
| 2 | retrieval / search_documents.rank / confirmed | 1602.49 | 0.000760 |
| 3 | retrieval / search_documents.rank / confirmed | 1845.12 | 0.000770 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5436.39 | 0.002420 |

Один запуск, мс: среднее 1812.131250, min–max 1602.487417–1988.786958, σ 159.421864.

Один запуск, USD: среднее 0.000807, min–max 0.000760–0.000890, σ 0.000059.

[Журнал повторов](../../../predictions.jsonl)
