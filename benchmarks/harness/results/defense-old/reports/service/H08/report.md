# Диагностика сбоя агента

- Разбор `28b9f612839549c3a641ed9fad2ec953`
- Трейс `ee360c2229f64f44ad46195aa2994785`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H08.json)

- `session.query` из `/trace/session/query` (SHA-256 `cc8a906cabb107872b3b255649a363a8f1113e825799a5f79e3d5b2a0d5c4f1e`)
- `build_parse_prompt.output.query` из `/trace/spans/build_parse_prompt/output/query` (SHA-256 `a2dcb601ac3fad8e2650531b39757756513af837fecbddb3cf8a516149ee435d`)
- `session.context` из `/trace/session/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `efd180063e2c27430138ec4cafd996a759ba5b711d3d66cfdce110de275122e3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7bab55d3ccdc64f9c2b6f71b795d2e5763a6ead05447e1847c3b5531baeef10a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1861.69 | 0.000860 |
| 2 | prompt / build_parse_prompt / probable | 1900.97 | 0.000880 |
| 3 | prompt / build_parse_prompt / probable | 1696.75 | 0.000760 |
| Консенсус | prompt / build_parse_prompt / probable | 5459.41 | 0.002500 |

Один запуск, мс: среднее 1819.803639, min–max 1696.746416–1900.974625, σ 88.480254.

Один запуск, USD: среднее 0.000833, min–max 0.000760–0.000880, σ 0.000052.

[Журнал повторов](../../../predictions.jsonl)
