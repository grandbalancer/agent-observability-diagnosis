# Диагностика сбоя агента

- Разбор `cc45f71135a34b0ead4bbc8f6d1fe3aa`
- Трейс `919d94da66aa43c28f0db4519d3c6f9c`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_075`; фильтры `{'format': 'pdf', 'source_type': 'url'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S72.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `ea161c2166724017e5710641f6913e09b8d6fe3e48d7545e2f71d41cf408149b`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `0b6c5c687ba57904228b22222265e81b0fdb06029b415616630c97a0b5ee04e9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `20616dfd48697aa52f4546ddd11bced215fdbb535f49ae61192ce665c02082ec`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `43eca62fa2132cca20ee4a0e1d5dd95021b2284d2fec3c641007b3c8f5ebedd8`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `06e5eaa1830480bb03b4d2694ddc0194a4db67e003ef8e4b1757816043b379fe`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e86ce33368f4c0f9176696a40771640afa8c798c698e9d1c5084f0ee336b0846`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4300.62 | 0.007628 |
| 2 | none / — / probable | 4338.79 | 0.007628 |
| 3 | none / — / probable | 4437.32 | 0.007628 |
| Консенсус | none / — / probable | 13076.73 | 0.022884 |

Один запуск, мс: среднее 4358.911639, min–max 4300.623458–4437.324375, σ 57.593596.

Один запуск, USD: среднее 0.007628, min–max 0.007628–0.007628, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
