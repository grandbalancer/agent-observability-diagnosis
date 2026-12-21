# Диагностика сбоя агента

- Разбор `138d0fa080be44ae82f06accd05548d2`
- Трейс `0d34793e905d41d99847059f5fd009c7`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_020`.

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
| 1 | none / — / probable | 7739.14 | 0.008138 |
| 2 | none / — / probable | 6966.56 | 0.008678 |
| 3 | none / — / probable | 5823.89 | 0.007998 |
| Консенсус | none / — / probable | 20529.58 | 0.024814 |

Один запуск, мс: среднее 6843.192958, min–max 5823.886917–7739.136500, σ 786.748147.

Один запуск, USD: среднее 0.008271, min–max 0.007998–0.008678, σ 0.000293.

[Журнал повторов](../../../predictions.jsonl)
