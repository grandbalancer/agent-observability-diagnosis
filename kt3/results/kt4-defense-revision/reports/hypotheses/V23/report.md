# Диагностика сбоя агента

- Разбор `ab1f023ef83c42359f83365b5654876e`
- Трейс `9ce2fdbe10eb44969e2fcf0d7beb20df`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_080`, `doc_079`, `doc_078`, `doc_077`, `doc_076`, фильтры `{'source_type': 'url', 'uploaded_at': {'gte': '2026-09-20', 'lt': '2026-09-27'}}`.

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

[Сохранённые значения](../../../traces/V23.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b39ca8344d1d0a267954241f218e22559f9c36e79e8aaa55c714de9e74ea78ac`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f611f155a8ac38c4c26a655b95d47a94e741048d540667885f064e662c855d11`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `adf9d9692d9d2603940d6e5d3e594788f7c06362b07386732e3283262bdb4f27`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `01f27780fd0b7580cf0f3730b9ccf167236d30109fe3ce399cfea59da5d4ea72`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0f9dd445c4cf723465fa70df650f33eb3d8f275b0c0030f43f2070b8950820e3`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `67ab5cdc6dbe08a3931ae8d744b8a4fa820a00607025354fe9e3d4ac20133444`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9504eb40d20a393a2f6f0d8ffca7cac95dcadf8f6ec8bf80dad1e84dde7c1764`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6775.29 | 0.009904 |
| 2 | none / — / probable | 6197.57 | 0.009614 |
| 3 | none / — / probable | 10788.32 | 0.011934 |
| Консенсус | none / — / probable | 23761.18 | 0.031452 |

Один запуск, мс: среднее 7920.394028, min–max 6197.565584–10788.322292, σ 2041.601003.

Один запуск, USD: среднее 0.010484, min–max 0.009614–0.011934, σ 0.001032.

[Журнал повторов](../../../predictions.jsonl)
