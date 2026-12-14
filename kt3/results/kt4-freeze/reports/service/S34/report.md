# Диагностика сбоя агента

- Разбор `d49fc03f8ad241bc9676735b71c33896`
- Трейс `b88eb3d78e1f4c738db41a3b96798491`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; фильтры `{'content_date': {'gte': '2026-01-01', 'lt': '2027-01-01'}}`.

Отклонено при проверке по источнику — `doc_ids.doc_020`.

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

[Сохранённые значения](../../../traces/S34.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `5773e5cb158a413b90a17e33a37c6967900bd776ea3781b74166a534b794b443`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e336b4ec6e9ef5634b59e8b0f02eb9048e13acba68abaa0e927689672d15576f`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `bc10bad1dec1e2b8d7a4e3ad1b1e7009f2e4da13d678d5922d2665a135ed8ba3`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `e37fc358a08f9b0273ec14e8f2a8c49ea9fee9f3c0f51ec13aed3a720459fc58`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `5f535e5e93ad76b75193979356b5c3efd42f07e65d02753e64b6fac753b9ee33`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `c40bce7e1b49f46e4a6c9894f66614bb8eca21ba6ad172a84f19d61c51285bd7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5509.82 | 0.008818 |
| 2 | none / — / probable | 5932.16 | 0.007718 |
| 3 | none / — / probable | 2503.90 | 0.007448 |
| Консенсус | none / — / probable | 13945.88 | 0.023984 |

Один запуск, мс: среднее 4648.626944, min–max 2503.902250–5932.158708, σ 1526.319218.

Один запуск, USD: среднее 0.007995, min–max 0.007448–0.008818, σ 0.000593.

[Журнал повторов](../../../predictions.jsonl)
