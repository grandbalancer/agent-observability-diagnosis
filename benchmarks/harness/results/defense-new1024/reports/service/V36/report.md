# Диагностика сбоя агента

- Разбор `f674f29051d14ce098039afef3ec3aa8`
- Трейс `960287255397430596849f9141d62f9f`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_034`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.021 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V36.json)

- `session.query` из `/trace/session/query` (SHA-256 `693d44e7bd2b00085588166a54fb7f19109fb3af52a52f9863e6c080d4455c09`)
- `build_parse_prompt.output.query` из `/trace/spans/build_parse_prompt/output/query` (SHA-256 `a2dcb601ac3fad8e2650531b39757756513af837fecbddb3cf8a516149ee435d`)
- `session.context` из `/trace/session/context` (SHA-256 `9e5cda6251b8102f554226238fb11c11780fd55f5fa8f80c51c99997c993a831`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `02c260b0914d7644d0e616bc4968c85ec4a11e905c2bb95e2b566e4285a67e7c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7bab55d3ccdc64f9c2b6f71b795d2e5763a6ead05447e1847c3b5531baeef10a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1563.45 | 0.000776 |
| 2 | prompt / build_parse_prompt / confirmed | 1929.72 | 0.000956 |
| 3 | prompt / build_parse_prompt / confirmed | 1667.03 | 0.000876 |
| Консенсус | prompt / build_parse_prompt / confirmed | 5160.20 | 0.002608 |

Один запуск, мс: среднее 1720.067389, min–max 1563.445042–1929.724083, σ 154.163475.

Один запуск, USD: среднее 0.000869, min–max 0.000776–0.000956, σ 0.000074.

[Журнал повторов](../../../predictions.jsonl)
