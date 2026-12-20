# Диагностика сбоя агента

- Разбор `0aa32e0235074bd4b349459f5e9ae02a`
- Трейс `9feeca22f8a54d9f956d2bbac3fe6ba7`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_007`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_007` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `выбору`, `заявление`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_007`, `index:doc_007`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_007']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S21.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_007` из `/source_manifest/doc_007` (SHA-256 `b45a2cde932b7d1284470e51ee5dc0bc78b35a76024d95cc966be8a88b879a1d`)
- `index:doc_007` из `/index_snapshot/doc_007` (SHA-256 `dc116442e8e3539c38c876dc10920ef3d2e01b62c17941804534f3e5fa6feaa4`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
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
| 1 | retrieval / search_documents.rank / confirmed | 1996.75 | 0.000858 |
| 2 | retrieval / search_documents.rank / confirmed | 1783.26 | 0.000768 |
| 3 | retrieval / search_documents.rank / confirmed | 1686.15 | 0.000768 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5466.16 | 0.002394 |

Один запуск, мс: среднее 1822.053097, min–max 1686.145375–1996.751375, σ 129.737047.

Один запуск, USD: среднее 0.000798, min–max 0.000768–0.000858, σ 0.000042.

[Журнал повторов](../../../predictions.jsonl)
