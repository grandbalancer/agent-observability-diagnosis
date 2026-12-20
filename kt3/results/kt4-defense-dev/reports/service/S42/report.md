# Диагностика сбоя агента

- Разбор `039f0d4a493c4857b1d7507187992a30`
- Трейс `0d782d0d171f4edb973eb2457d64c483`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_045`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_045` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `report`, `research`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_045`, `index:doc_045`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.006 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_045']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S42.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_045` из `/source_manifest/doc_045` (SHA-256 `f45cf0fef8574768a48b4a4e406b1763d139621043d4fb63c7a67849a6b24c75`)
- `index:doc_045` из `/index_snapshot/doc_045` (SHA-256 `ed75659f7c88ca5dbe6423312a1267309f62f6320daf5c8e3f505359a2c80c03`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `ab7e67c38f57476f2268ef57abcb297107fe292e8be600d7bb871d8435d30d01`)
- `request.complaint` из `/request/complaint` (SHA-256 `1f3de12d3fdf58d1e674add8c99be5d1c09e39fc479db70217e7d5162bb6539a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `8bc779bc1e221a9ab2dac736a50e828954006b5fefadee71da40a8635aed4fa0`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2a98281d1643a08771da1dd154d25a3e5dce6326341e11947289a402b4fa1634`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 2214.79 | 0.000924 |
| 2 | retrieval / search_documents.rank / confirmed | 1228.34 | 0.000564 |
| 3 | retrieval / search_documents.rank / confirmed | 1874.23 | 0.000774 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5317.37 | 0.002262 |

Один запуск, мс: среднее 1772.455570, min–max 1228.342833–2214.791084, σ 409.095743.

Один запуск, USD: среднее 0.000754, min–max 0.000564–0.000924, σ 0.000148.

[Журнал повторов](../../../predictions.jsonl)
