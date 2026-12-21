# Диагностика сбоя агента

- Разбор `97a3d6eb864742b5984111265fbdff22`
- Трейс `ffbd21a899044db6af332619b9b93836`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_002`.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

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

[Сохранённые значения](../../../traces/S71.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `76524b309f0bdb1aff44c22601409151ff0ce9e9ed4d230c507a8e43e2337eb9`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `4050f864fb7f40b02d420303b777fc92225e7304eb2456997e17a7d5fda78738`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `2270899d8b4c7ec7804e03ab9aee54d5848bf1686b88e6bc71da12233202db79`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `69d3bff5c4bc522d3fb9aba624b3c8b763018d94b27ff077b1024c4919c7d03e`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `73369612c30292397ec8bce252023964e7072cea2af8a9b7a0e8c472e22f253f`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `b2ea58a58536d568781790419539011cc16aa5abda722bccff467c6c8d2fecae`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 1.80 | 0.000000 |
| 2 | none / — / probable | 1.28 | 0.000000 |
| 3 | none / — / probable | 1.26 | 0.000000 |
| Консенсус | none / — / probable | 4.34 | 0.000000 |

Один запуск, мс: среднее 1.447555, min–max 1.261958–1.803041, σ 0.251448.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
