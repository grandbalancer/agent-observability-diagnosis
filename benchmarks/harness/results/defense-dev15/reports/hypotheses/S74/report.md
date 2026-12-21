# Диагностика сбоя агента

- Разбор `4236ef3480364dc0b623160418538c29`
- Трейс `314f4381a2aa42a7997a7cb13b302c66`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_002`.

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

[Сохранённые значения](../../../traces/S74.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `76524b309f0bdb1aff44c22601409151ff0ce9e9ed4d230c507a8e43e2337eb9`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f02d1af1be18413c0a1ae7f7c716837e7ca794323eca637ab176b93e4cf332e3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1f98d76e832d3a49d7e5e53b1d2718ed10d6a34dd1d8840ec48f996a62732125`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `69d3bff5c4bc522d3fb9aba624b3c8b763018d94b27ff077b1024c4919c7d03e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `73369612c30292397ec8bce252023964e7072cea2af8a9b7a0e8c472e22f253f`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `b2ea58a58536d568781790419539011cc16aa5abda722bccff467c6c8d2fecae`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3312.90 | 0.007796 |
| 2 | none / — / probable | 3448.33 | 0.007886 |
| 3 | none / — / probable | 4065.68 | 0.007946 |
| Консенсус | none / — / probable | 10826.91 | 0.023628 |

Один запуск, мс: среднее 3608.969098, min–max 3312.898834–4065.676625, σ 327.639892.

Один запуск, USD: среднее 0.007876, min–max 0.007796–0.007946, σ 0.000062.

[Журнал повторов](../../../predictions.jsonl)
