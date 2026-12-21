# Диагностика сбоя агента

- Разбор `53a08037f0494c5e8a2e6a681de0e91c`
- Трейс `af4389bc575d4bd4bf6ebd6aa662c42a`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_039`.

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

[Сохранённые значения](../../../traces/Q48.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `389d8d3ce6fd3916271ab51e852b2491be7b2a0a40a0d8477ce388bac2fd3f71`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `87e40059e26e39f17768884af22d4b1c6aea49748c48c7b8ef4fcf3a73f26584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6d433b5f31470a249838bc09d4ad0eb2992eed065980390c9b85f807d1a68d4`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `455e568e5e721a38424a03be87a4c9d319eb46355049e5043e9236f6f447b573`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1223802634348ccc7ef03dfa2cf7b6a9008e44b14a7a379e6278386aa50aaee4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6dccad2637667ca40fc5e9ff58b233486388aceb31def576ccb874a228554d0`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6187.74 | 0.009520 |
| 2 | — / — / unresolved | 4934.41 | 0.009010 |
| 3 | none / — / probable | 4374.25 | 0.008530 |
| Консенсус | none / — / probable | 15496.41 | 0.027060 |

Один запуск, мс: среднее 5165.470709, min–max 4374.254125–6187.743084, σ 758.166928.

Один запуск, USD: среднее 0.009020, min–max 0.008530–0.009520, σ 0.000404.

[Журнал повторов](../../../predictions.jsonl)
