# Диагностика сбоя агента

- Разбор `cee8a3c8be114eac91e9a780a0ec10b7`
- Трейс `bfe0583388ba47bdaa819b8d30ca9c0b`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_076`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_076` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `html`, `miniaudio`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_076`, `index:doc_076`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_076']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q32.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_076` из `/source_manifest/doc_076` (SHA-256 `39119d1a01f39f5ca4a57bd1146a715683c5357d5ebd152d7b9264a8df70e25d`)
- `index:doc_076` из `/index_snapshot/doc_076` (SHA-256 `802fd8d283182e6bc8b196a0f474c335545b14931adb8defaa423ace78a75eab`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `8353ecd278cabfd9cd6b2d8ab8b719496c335809f23aa7b890133195d4e2738d`)
- `request.complaint` из `/request/complaint` (SHA-256 `c2e90609473abcbd9dd6ac89d6db4bd44c1b06c98e86102f28ccb40d487d0438`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ffe138a5f41a1b85514a7e0148cf8f7ad1cd6eae9f5225b86fa2425848a5d7fc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5f609801a00ed7094065de3dc10ec069ad35fa3121242ac3e514698ec26364cb`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1283.99 | 0.000576 |
| 2 | retrieval / search_documents.rank / confirmed | 1643.12 | 0.000796 |
| 3 | retrieval / search_documents.rank / confirmed | 1176.78 | 0.000576 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4103.89 | 0.001948 |

Один запуск, мс: среднее 1367.963764, min–max 1176.777625–1643.122084, σ 199.428824.

Один запуск, USD: среднее 0.000649, min–max 0.000576–0.000796, σ 0.000104.

[Журнал повторов](../../../predictions.jsonl)
