# Диагностика сбоя агента

- Разбор `6957f31c460f43c88b406d4b69c3cf6a`
- Трейс `22fdb7ac45a34ec7a27978717a24ff34`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_018`.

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

[Сохранённые значения](../../../traces/Q41.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `7d29859d731e8fa4def99a910db7ce7a85c7b6ecb6e893a98a09bb8eddb3f68e`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `28eec5f583688f412056076b3e9d5d4195e7f4981a102e085dfb09ba89a48659`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9c2c063151b9860ccd3bed7c8d4632a62560883be2e247f064e2f6a9c716c837`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a3e41618490d72e1e81f619119b0303175889533dc2fa0276eb011f3f506420a`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cb28a1470e16e4f14625e8f73b527278600bb21d935688ab21d231e3b88e08e5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `866870a2ae008fc1901f52de7e6c1aef108557e3f079c44911f765802d9ff42a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0da09d036baea5f841624b32beee3510c58c31b32f4b4d4426ea51822354c161`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3618.92 | 0.008134 |
| 2 | none / — / probable | 3657.23 | 0.008144 |
| 3 | none / — / probable | 3929.53 | 0.008304 |
| Консенсус | none / — / probable | 11205.68 | 0.024582 |

Один запуск, мс: среднее 3735.226527, min–max 3618.921416–3929.531458, σ 138.281424.

Один запуск, USD: среднее 0.008194, min–max 0.008134–0.008304, σ 0.000078.

[Журнал повторов](../../../predictions.jsonl)
