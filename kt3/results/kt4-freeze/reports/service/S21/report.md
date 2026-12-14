# Диагностика сбоя агента

- Разбор `7bd6e64cfc2f4d4fbea1451acb62011f`
- Трейс `a568e4e670e242819cba76f1b7990824`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_007`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_007 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_007`, `index:doc_007`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_007']` (count=1).

Точные подстановки — в журнале, analysis_id `7bd6e64cfc2f4d4fbea1451acb62011f`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S21.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_007` — `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `index:doc_007` — `/index_snapshot/doc_007` (SHA-256 `dc116442e8e3539c38c876dc10920ef3d2e01b62c17941804534f3e5fa6feaa4`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `bbaf7576084d57ac4a87437fa13d8bed6d345c7e140b864bf1f6439fe8914a47`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `04aac35312f8874be97258fef31b35938d48128de3a75540ebdd0f787a5d018e`)
- `request.complaint` — `/request/complaint` (SHA-256 `88f975c8ec82e92faa6f5c57f87c10999147961182b04be778d272ffefa0c9bb`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `074651d001894b5ea31ac3fce1add670edc28609e34dbb925b22cb81482b4dc7`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `ca399df942e358c70c60a3e32929df978e68ba09650775667a6d21dacfce9cc5`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1462.85 | 0.000608 |
| 2 | retrieval / search_documents.rank / confirmed | 1587.63 | 0.000608 |
| 3 | retrieval / search_documents.rank / confirmed | 1855.10 | 0.000608 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4905.58 | 0.001824 |

Один запуск, мс: среднее 1635.194056, min–max 1462.854959–1855.096292, σ 163.625599.

Один запуск, USD: среднее 0.000608, min–max 0.000608–0.000608, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
