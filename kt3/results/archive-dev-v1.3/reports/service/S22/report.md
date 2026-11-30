# Диагностика сбоя агента

- Разбор `9548b82d22604d07addc73c108507378`
- Трейс `611298afd6004762bacda13fe43ff4ae`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_023`, `index:doc_023`, `index:idx-2026-10-23-a` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S22.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_023` — `/source_manifest/doc_023` (SHA-256 `4bdceb396c4ab95456e94d78e3ff4db738b7c491816a000a0f0947b98e241674`)
- `index:doc_023` — `/index_snapshot/doc_023` (SHA-256 `95bae196825e9c0df3b49254d42ac56dbfabb19fb61f5ec04660161da0f35321`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `45bb8ffbf7418f04a9d664f2ee6349aeacdafbe1d48072ed28ff98b0c6fd3e10`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `f0a361fe3274aea611df78896f29dcabc44996494d530730dc8d8a874ef8b5b3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0ebd873aca32ef9455abb1af54ef8bfe1b0133e26dd2eef1b8b2852dae93219e`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

[Журнал повторов](../../../predictions.jsonl)
