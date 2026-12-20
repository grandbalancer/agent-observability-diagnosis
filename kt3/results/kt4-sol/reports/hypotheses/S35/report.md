# Диагностика сбоя агента

- Разбор `2f72e27c83e54280803b5a2f2e92ec7c`
- Трейс `a3b7d99c92734545b602d1cf82bba091`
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
| 1 | none / — / probable | 2769.89 | 0.007174 |
| 2 | none / — / probable | 2124.08 | 0.007174 |
| 3 | none / — / probable | 1973.18 | 0.007174 |
| Консенсус | none / — / probable | 6867.15 | 0.021522 |

Один запуск, мс: среднее 2289.049695, min–max 1973.180459–2769.892208, σ 345.542607.

Один запуск, USD: среднее 0.007174, min–max 0.007174–0.007174, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
