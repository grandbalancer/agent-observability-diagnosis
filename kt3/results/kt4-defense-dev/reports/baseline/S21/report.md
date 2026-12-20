# Диагностика сбоя агента

- Разбор `a2032d3ff8f743358dea968637c22a8d`
- Трейс `9feeca22f8a54d9f956d2bbac3fe6ba7`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_007`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Файл, названный в жалобе, есть в источнике и отсутствует в выдаче. `doc_007` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `выбору`, `заявление`. `search_documents.output.results`, `source:doc_007`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S21.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_007` из `/source_manifest/doc_007` (SHA-256 `b45a2cde932b7d1284470e51ee5dc0bc78b35a76024d95cc966be8a88b879a1d`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `bbaf7576084d57ac4a87437fa13d8bed6d345c7e140b864bf1f6439fe8914a47`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `04aac35312f8874be97258fef31b35938d48128de3a75540ebdd0f787a5d018e`)
- `request.complaint` из `/request/complaint` (SHA-256 `88f975c8ec82e92faa6f5c57f87c10999147961182b04be778d272ffefa0c9bb`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `074651d001894b5ea31ac3fce1add670edc28609e34dbb925b22cb81482b4dc7`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ca399df942e358c70c60a3e32929df978e68ba09650775667a6d21dacfce9cc5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 3.80 | 0.000000 |
| 2 | retrieval / search_documents.rank / probable | 3.11 | 0.000000 |
| 3 | retrieval / search_documents.rank / probable | 2.75 | 0.000000 |
| Консенсус | retrieval / search_documents.rank / probable | 9.67 | 0.000000 |

Один запуск, мс: среднее 3.221667, min–max 2.751792–3.801500, σ 0.435538.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
