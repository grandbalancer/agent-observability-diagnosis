# Диагностика сбоя агента

- Разбор `5f88aceb1b4241d1a2baafd5b2358685`
- Трейс `7e227a0589554f739f31ab06af9ace84`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S65.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `1fe278a7b924e37806f84ba924fe2f39be0dd2d08f590934ae0511860f19e41a`)
- `parse_query.output.search_text` из `/trace/spans/parse_query/output/search_text` (SHA-256 `f42dab2a846b6ca4874a3e3e18348f399474e1fe1c51d5931d33b75d0f8b6fec`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `dc5fbdba65494cbca7eead28e1c39de72af39d57b7d0704aa7ea10f962ff5ed0`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `87b08a7ab6fd6fe1e9eee5b7a3d74de5294ac3f59e7a40f9d5260b9ecfbfd50d`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `d1b8a334669f52ef30d92de4e9b8c1062878057a4b26447277c89537aaa41d67`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `dc5fbdba65494cbca7eead28e1c39de72af39d57b7d0704aa7ea10f962ff5ed0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1619.01 | 0.000756 |
| 2 | model / parse_query / probable | 1744.27 | 0.000776 |
| 3 | model / parse_query / probable | 1592.77 | 0.000786 |
| Консенсус | model / parse_query / probable | 4956.05 | 0.002318 |

Один запуск, мс: среднее 1652.018291, min–max 1592.774750–1744.273833, σ 66.107676.

Один запуск, USD: среднее 0.000773, min–max 0.000756–0.000786, σ 0.000012.

[Журнал повторов](../../../predictions.jsonl)
