# Диагностика сбоя агента

- Разбор `c35825a5830c4bde8a92e53a32356a88`
- Трейс `ef3c928725bf4e4492142b199551a5bb`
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
| 1 | none / — / probable | 2970.43 | 0.007746 |
| 2 | none / — / probable | 3293.39 | 0.007916 |
| 3 | none / — / probable | 3261.68 | 0.007956 |
| Консенсус | none / — / probable | 9525.51 | 0.023618 |

Один запуск, мс: среднее 3175.168444, min–max 2970.427667–3293.394125, σ 145.351252.

Один запуск, USD: среднее 0.007873, min–max 0.007746–0.007956, σ 0.000091.

[Журнал повторов](../../../predictions.jsonl)
