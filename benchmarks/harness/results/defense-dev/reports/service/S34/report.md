# Диагностика сбоя агента

- Разбор `caa926f8cf8e41ac87352232c0f18629`
- Трейс `12bcb4e09a374c38ae75e70e94465fe2`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_020`.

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

[Сохранённые значения](../../../traces/S34.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5773e5cb158a413b90a17e33a37c6967900bd776ea3781b74166a534b794b443`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e336b4ec6e9ef5634b59e8b0f02eb9048e13acba68abaa0e927689672d15576f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `bc10bad1dec1e2b8d7a4e3ad1b1e7009f2e4da13d678d5922d2665a135ed8ba3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e37fc358a08f9b0273ec14e8f2a8c49ea9fee9f3c0f51ec13aed3a720459fc58`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `5f535e5e93ad76b75193979356b5c3efd42f07e65d02753e64b6fac753b9ee33`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c40bce7e1b49f46e4a6c9894f66614bb8eca21ba6ad172a84f19d61c51285bd7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4989.69 | 0.008432 |
| 2 | none / — / probable | 5577.65 | 0.008772 |
| 3 | none / — / probable | 5360.04 | 0.008662 |
| Консенсус | none / — / probable | 15927.38 | 0.025866 |

Один запуск, мс: среднее 5309.125819, min–max 4989.688292–5577.649208, σ 242.718900.

Один запуск, USD: среднее 0.008622, min–max 0.008432–0.008772, σ 0.000142.

[Журнал повторов](../../../predictions.jsonl)
