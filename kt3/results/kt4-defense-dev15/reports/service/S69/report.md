# Диагностика сбоя агента

- Разбор `9cd41d09ff7c482899a0a5f36d7be7e2`
- Трейс `cf82a3972d4745d3ac8da4bcaaa16090`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `no_result`.

Источник не подтвердил `filters.uploaded_at`.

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

[Сохранённые значения](../../../traces/S69.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `fa94e71e6ee73ffee1f813e025dcf60edf11a43646f6d8721f72025118d332a1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0e2a480c998ab5d352419dc7dcc10f3ba5077bdc40922db6d3d252000b93a60e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 7281.46 | 0.009370 |
| 2 | none / — / probable | 7009.33 | 0.009580 |
| 3 | none / — / probable | 5380.80 | 0.008760 |
| Консенсус | none / — / probable | 19671.60 | 0.027710 |

Один запуск, мс: среднее 6557.198417, min–max 5380.802667–7281.459083, σ 839.223174.

Один запуск, USD: среднее 0.009237, min–max 0.008760–0.009580, σ 0.000348.

[Журнал повторов](../../../predictions.jsonl)
