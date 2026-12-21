# Диагностика сбоя агента

- Разбор `88600868655e41f9813219d8a55df1da`
- Трейс `a806180ca97c4396a5d4d764f74b6c3c`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_030`, фильтры `{'format': 'pdf', 'source_type': 'file'}`.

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

[Сохранённые значения](../../../traces/Q05.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `7edbc55c09d6d5cf5ebc6bddca669ce260c7b2ad65a5932de193a3f25cc234e2`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `bb1f5540162f0a7102750a22208b9c82090562a7de1763f32e6b2726d03dd90a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `338c0e3d792160d669e7b10a2a1a09b3715914cf9c470f5400280674137f447e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6d0fc5e6538d7016e6c2d0e5a01f43c61b6f6e38590511b7a5318c1b0c034ab9`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9ebf4164e27cb353771b912e845d113e528e8d0c9f9aa7d4ee2b4c776dbcf001`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `750c37663691b08765024469d4a6b79e8fb6aa9c074ac3f202dc84725d8acabf`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a72bb83c07f6161bd068ff4c3c9bf10e2797723c691511a9a106915cf764739b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3016.33 | 0.008164 |
| 2 | none / — / probable | 2762.30 | 0.008044 |
| 3 | none / — / probable | 3216.91 | 0.008294 |
| Консенсус | none / — / probable | 8995.53 | 0.024502 |

Один запуск, мс: среднее 2998.511625, min–max 2762.303000–3216.906500, σ 186.018069.

Один запуск, USD: среднее 0.008167, min–max 0.008044–0.008294, σ 0.000102.

[Журнал повторов](../../../predictions.jsonl)
