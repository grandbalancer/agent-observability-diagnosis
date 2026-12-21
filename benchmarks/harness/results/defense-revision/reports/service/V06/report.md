# Диагностика сбоя агента

- Разбор `04e0e94bb1b54144a3cd2c11457e03db`
- Трейс `7e1377b580d74ef3bcb537f00d03caf9`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Ответ после замены прошёл проверку. В журнале остались ошибки вызовов `search_documents`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results`, `index:uploaded_at=2026-10-04` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V06.json)

- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `844efd76c3f149d1c9069f7c7c86338b11d10d1e61abc361e1d031e626221874`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `44c63e79cb6be205909edf7cadc5793107dea7f44e145b27cfa66c9c50ecf5fa`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `index:uploaded_at=2026-10-04` из `/lookups/index_by_date/2026-10-04` (SHA-256 `a796fae28d3c640aa6ca0810fe5c381cc84ea82f753429eb9cf8e5654964909f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `29f925c59df344335895b50731ac75188f873ca696623fd1a87e361a891fb5cf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3f14e49b7dfd8abc77aeb4b7e37b7501534e917aded19302c25d53ceebdfe8be`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1790.17 | 0.000750 |
| 2 | tool / search_documents / confirmed | 1497.76 | 0.000760 |
| 3 | tool / search_documents / confirmed | 1661.30 | 0.000740 |
| Консенсус | tool / search_documents / confirmed | 4949.23 | 0.002250 |

Один запуск, мс: среднее 1649.744861, min–max 1497.762833–1790.168459, σ 119.653557.

Один запуск, USD: среднее 0.000750, min–max 0.000740–0.000760, σ 0.000008.

[Журнал повторов](../../../predictions.jsonl)
