# Диагностика сбоя агента

- Разбор `c565218697aa4ce39c3f4877b699656e`
- Трейс `9778d526180741eab1596609891befad`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_075`, фильтры `{'format': 'pdf', 'source_type': 'url'}`.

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

[Сохранённые значения](../../../traces/S72.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ea161c2166724017e5710641f6913e09b8d6fe3e48d7545e2f71d41cf408149b`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0b6c5c687ba57904228b22222265e81b0fdb06029b415616630c97a0b5ee04e9`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `20616dfd48697aa52f4546ddd11bced215fdbb535f49ae61192ce665c02082ec`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `43eca62fa2132cca20ee4a0e1d5dd95021b2284d2fec3c641007b3c8f5ebedd8`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `06e5eaa1830480bb03b4d2694ddc0194a4db67e003ef8e4b1757816043b379fe`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `e86ce33368f4c0f9176696a40771640afa8c798c698e9d1c5084f0ee336b0846`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5957.73 | 0.009484 |
| 2 | none / — / probable | 5952.36 | 0.009454 |
| 3 | none / — / probable | 9997.47 | 0.011514 |
| Консенсус | none / — / probable | 21907.56 | 0.030452 |

Один запуск, мс: среднее 7302.519652, min–max 5952.356791–9997.471708, σ 1905.620136.

Один запуск, USD: среднее 0.010151, min–max 0.009454–0.011514, σ 0.000964.

[Журнал повторов](../../../predictions.jsonl)
