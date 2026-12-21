# Диагностика сбоя агента

- Разбор `3108a90707224036bfc78d8ccf5845a3`
- Трейс `8d6a37c154e441b8bdd15ca93220fbe8`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `refuse`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V25.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0c1a7a2c718a31078e0761485cb68a9ec6ee31d053b90505aa5a785115b262a9`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6871740c39078bbd8fd66e0cd18553b0d0c5d172536cc124c86646c6a46be151`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2bc84be52aab5437df56b3825a8a70621388ab3574ff82a82e979a3970fdd5b3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 2858.75 | 0.007640 |
| 2 | none / — / probable | 3113.38 | 0.007730 |
| 3 | none / — / probable | 2854.18 | 0.007630 |
| Консенсус | none / — / probable | 8826.31 | 0.023000 |

Один запуск, мс: среднее 2942.104459, min–max 2854.177750–3113.380834, σ 121.125100.

Один запуск, USD: среднее 0.007667, min–max 0.007630–0.007730, σ 0.000045.

[Журнал повторов](../../../predictions.jsonl)
