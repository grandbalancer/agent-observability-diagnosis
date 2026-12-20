# Диагностика сбоя агента

- Разбор `cdba3d275d3a4f7298df71c5998423df`
- Трейс `87b9a1f4a45c494181930fa10639427e`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_006`, `doc_007`, `doc_008`; фильтры `{'format': 'docx', 'source_type': 'file', 'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-19'}}`.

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

[Сохранённые значения](../../../traces/S75.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `25c6daac563b88cc583b862826da0cdaa2363c72aebfc24780a09d53882570ed`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d6998910c3b0888fd6c384b346f8c7245cdc90f6e00197c78a20c6f6ec8c3b5a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `7bc72ba497e1a7520ce81d0bc06dc935fa53a077e6705a42d9f5c229bf993bba`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fcb1d7d94ae115c12374ec5acf2fa2e406ab6d4510993d3ee7a0c581d37ae61f`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `a27643be33a5f5fde614179d41effa8e3de10dfab487a1f219c7c55817771111`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3284f3be14f8da69ddc98c05df3cc634d561987d3c7bd9af78f41430f168a208`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `987ffd4a4ca933e2fd21169e5c4fb3618bf7cb1582d5d25dbc40d1c421186cf3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 7358.24 | 0.008240 |
| 2 | none / — / probable | 3657.91 | 0.008110 |
| 3 | none / — / probable | 3841.57 | 0.008170 |
| Консенсус | none / — / probable | 14857.72 | 0.024520 |

Один запуск, мс: среднее 4952.573320, min–max 3657.910250–7358.235459, σ 1702.711732.

Один запуск, USD: среднее 0.008173, min–max 0.008110–0.008240, σ 0.000053.

[Журнал повторов](../../../predictions.jsonl)
