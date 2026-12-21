# Диагностика сбоя агента

- Разбор `66ee659f07de430f84122fef86d5f51e`
- Трейс `afb0eb1fcb1b4bd4bb2c33ce1e4a7e02`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `no_result`.

Источник не подтвердил `filters.filename`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V35.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `15018cf11b10273307e532f7ac1efe7a805eebf2829e8bc3ff9137b620b6d625`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4389d1f53bb0a22e5156f2b29fc6d0077cedb222aee58881448611122db8ab3e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4416.86 | 0.008644 |
| 2 | none / — / probable | 6320.24 | 0.009624 |
| 3 | none / — / probable | 5319.19 | 0.009014 |
| Консенсус | none / — / probable | 16056.30 | 0.027282 |

Один запуск, мс: среднее 5352.098500, min–max 4416.858667–6320.242750, σ 777.401555.

Один запуск, USD: среднее 0.009094, min–max 0.008644–0.009624, σ 0.000404.

[Журнал повторов](../../../predictions.jsonl)
