# Диагностика сбоя агента

- Разбор `b591a3e57dad4ba988cc3b6616a5fa6d`
- Трейс `4a464d94fc334e0a8659731cf9b45642`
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

[Сохранённые значения](../../../traces/S67.json)

- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0c1a7a2c718a31078e0761485cb68a9ec6ee31d053b90505aa5a785115b262a9`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `55f1b18170f83714227cd3a1562f6e961a6c2cb4787cc01447b7902b2616949d`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2bc84be52aab5437df56b3825a8a70621388ab3574ff82a82e979a3970fdd5b3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5552.39 | 0.008042 |
| 2 | none / — / probable | 6332.29 | 0.007492 |
| 3 | none / — / probable | 6121.94 | 0.007872 |
| Консенсус | none / — / probable | 18006.62 | 0.023406 |

Один запуск, мс: среднее 6002.205042, min–max 5552.387333–6332.289208, σ 329.457963.

Один запуск, USD: среднее 0.007802, min–max 0.007492–0.008042, σ 0.000230.

[Журнал повторов](../../../predictions.jsonl)
