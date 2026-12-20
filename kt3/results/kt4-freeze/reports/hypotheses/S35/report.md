# Диагностика сбоя агента

- Разбор `3ef9cba3fa26432788c76dcfe2870b19`
- Трейс `41cc6ec4a9744262ab5c81421b2bd7c5`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `refuse`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S35.json)

- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0c1a7a2c718a31078e0761485cb68a9ec6ee31d053b90505aa5a785115b262a9`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `7edf7b2af7c7a1be21ced9127f431d09b6c8e3fa54d40a3c68e89a73b66c28bf`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2bc84be52aab5437df56b3825a8a70621388ab3574ff82a82e979a3970fdd5b3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 2352.25 | 0.007404 |
| 2 | none / — / probable | 2411.67 | 0.007404 |
| 3 | none / — / probable | 3437.08 | 0.007174 |
| Консенсус | none / — / probable | 8201.00 | 0.021982 |

Один запуск, мс: среднее 2733.666375, min–max 2352.247666–3437.077541, σ 497.978126.

Один запуск, USD: среднее 0.007327, min–max 0.007174–0.007404, σ 0.000108.

[Журнал повторов](../../../predictions.jsonl)
