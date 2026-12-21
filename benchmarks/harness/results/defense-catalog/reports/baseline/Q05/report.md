# Диагностика сбоя агента

- Разбор `d172d3d9456e4083854dd45131eb9b5f`
- Трейс `2a9db484b8944030924adafb586536e5`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `bb1f5540162f0a7102750a22208b9c82090562a7de1763f32e6b2726d03dd90a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `338c0e3d792160d669e7b10a2a1a09b3715914cf9c470f5400280674137f447e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6d0fc5e6538d7016e6c2d0e5a01f43c61b6f6e38590511b7a5318c1b0c034ab9`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9ebf4164e27cb353771b912e845d113e528e8d0c9f9aa7d4ee2b4c776dbcf001`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `750c37663691b08765024469d4a6b79e8fb6aa9c074ac3f202dc84725d8acabf`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a72bb83c07f6161bd068ff4c3c9bf10e2797723c691511a9a106915cf764739b`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 6.28 | 0.000000 |
| 2 | — / — / unresolved | 3.91 | 0.000000 |
| 3 | — / — / unresolved | 4.03 | 0.000000 |
| Консенсус | — / — / unresolved | 14.22 | 0.000000 |

Один запуск, мс: среднее 4.741028, min–max 3.914500–6.283292, σ 1.091483.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
