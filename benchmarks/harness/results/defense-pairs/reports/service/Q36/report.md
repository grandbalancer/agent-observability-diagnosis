# Диагностика сбоя агента

- Разбор `d3c1bfacac2a42fba3596b11472f47f3`
- Трейс `dcd04f23cda749dca7fac470707fd428`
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
| `search_documents` | fail | База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results`, `index:uploaded_at=2026-10-09` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q36.json)

- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `3513e8c1ca58c6d1e9322eda3c6ce8cdf929b4d671d4f557c45412e13232abca`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `bfbf1a0079eee9551c8bf276693bd8acb66e1a46d7f7355a46aff680b79fbb45`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `index:uploaded_at=2026-10-09` из `/lookups/index_by_date/2026-10-09` (SHA-256 `18e40e2c10daabf4dba1c04e2ac9f8ae10ad2f89f054a12aeeaa0dd3093d696c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `71aa747dcef8afa36440da4fd34245fc25237d8e95d81518e125a1d650fed45c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `78f03e6aa9441d937159cd29f7fa8e34f940598271e6f16c2f232e1f02f317f4`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1888.64 | 0.000806 |
| 2 | tool / search_documents / confirmed | 1709.92 | 0.000756 |
| 3 | tool / search_documents / confirmed | 1172.24 | 0.000566 |
| Консенсус | tool / search_documents / confirmed | 4770.81 | 0.002128 |

Один запуск, мс: среднее 1590.270000, min–max 1172.242584–1888.642542, σ 304.461483.

Один запуск, USD: среднее 0.000709, min–max 0.000566–0.000806, σ 0.000103.

[Журнал повторов](../../../predictions.jsonl)
