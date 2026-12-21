# Диагностика сбоя агента

- Разбор `29a28bf2f04a4c0199775c4606ec7617`
- Трейс `e5b51960a6eb44ec9eb3ff8eb623f210`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_078`, фильтры `{'source_type': 'url', 'uploaded_at': {'gte': '2026-09-24', 'lt': '2026-09-25'}}`.

Источник не подтвердил `filters.format`.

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

[Сохранённые значения](../../../traces/Q47.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ac8ab99a95641289fac8cf4236c156eda15cc33d87f036efece8ccc91f37e2f0`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `3ff34c0e75a0eb1c87d9db7a614a81c0ffddd6e4fefcb3f51256ef87de334a62`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `594eeed524cb187b3200fd3992e7f2e5d0d01a3fdfd9c74410d78cd4e415389f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `3aa66b91b88909eeff3edcd0f6938d49ba87e9d94a48f541ed5768752b606f36`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `fb7a8d3050d9ee6e028e855cc6aa4ea3fb0ca35a2faa908b63206f6b3d4f7cc2`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `90856f745ddd3b4e446dda98435558acedd4c3bdb80923bbb193e9d97a07fe77`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3e0d57e1d96ad7d96857cc33c6a626d446f21030892f97c01ddded54f6a030ed`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5340.11 | 0.009058 |
| 2 | none / — / probable | 6134.25 | 0.009418 |
| 3 | none / — / probable | 4312.89 | 0.008598 |
| Консенсус | none / — / probable | 15787.26 | 0.027074 |

Один запуск, мс: среднее 5262.418722, min–max 4312.894583–6134.249875, σ 745.591901.

Один запуск, USD: среднее 0.009025, min–max 0.008598–0.009418, σ 0.000336.

[Журнал повторов](../../../predictions.jsonl)
