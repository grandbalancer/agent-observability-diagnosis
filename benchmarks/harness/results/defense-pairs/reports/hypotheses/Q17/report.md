# Диагностика сбоя агента

- Разбор `7daf6d916c8845d38b9d390f42421f7d`
- Трейс `c773560189684c45804a5781a1a2b4dc`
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

[Сохранённые значения](../../../traces/Q17.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0c1a7a2c718a31078e0761485cb68a9ec6ee31d053b90505aa5a785115b262a9`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9b4c796f9286f5161919bade942e5dbfdfe606396a71bdc8a633133dd5d4c59a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2bc84be52aab5437df56b3825a8a70621388ab3574ff82a82e979a3970fdd5b3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 2828.04 | 0.007694 |
| 2 | none / — / probable | 3125.58 | 0.007844 |
| 3 | none / — / probable | 2818.74 | 0.007734 |
| Консенсус | none / — / probable | 8772.36 | 0.023272 |

Один запуск, мс: среднее 2924.118653, min–max 2818.735542–3125.579458, σ 142.504946.

Один запуск, USD: среднее 0.007757, min–max 0.007694–0.007844, σ 0.000063.

[Журнал повторов](../../../predictions.jsonl)
