# Диагностика сбоя агента

- Разбор `40263a5712b541d386f8b2bd120c9010`
- Трейс `39c19fbbaba74565b2dc12d0b2cfeb6a`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_039`, фильтры `{'uploaded_at': {'gte': '2026-10-09', 'lt': '2026-10-10'}}`.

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

[Сохранённые значения](../../../traces/Q31.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e93ca734ef07d004b9105374c32516016593ed0ac59c66423cda79ee5671d5d2`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `71aa747dcef8afa36440da4fd34245fc25237d8e95d81518e125a1d650fed45c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `78f03e6aa9441d937159cd29f7fa8e34f940598271e6f16c2f232e1f02f317f4`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b6f537faaaa4890f52e4fdd609b55ecf7b2c64d206517c004d0bff09ad9b2879`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `ce8bce9bb742b8514dd8c687b321a94831053a97abce8e4c2c08c6b3b0d14734`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `9e0ee2461b70da73c93ae15a4a50fbdba2ee667de3a8fe571cd639735c5ff543`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9c4c9681fbd60246eb650bc294647486cc479b016282526b36738478c70532bd`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5012.57 | 0.009026 |
| 2 | none / — / probable | 5920.71 | 0.009316 |
| 3 | none / — / probable | 4959.48 | 0.009006 |
| Консенсус | none / — / probable | 15892.76 | 0.027348 |

Один запуск, мс: среднее 5297.585528, min–max 4959.480875–5920.710583, σ 441.148584.

Один запуск, USD: среднее 0.009116, min–max 0.009006–0.009316, σ 0.000142.

[Журнал повторов](../../../predictions.jsonl)
