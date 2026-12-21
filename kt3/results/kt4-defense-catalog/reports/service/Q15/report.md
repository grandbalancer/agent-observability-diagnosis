# Диагностика сбоя агента

- Разбор `c3e02adbe61d47968fe27503bfc7fa54`
- Трейс `96fbd79521f449c8a71e2a992500c953`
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

[Сохранённые значения](../../../traces/Q15.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `76524b309f0bdb1aff44c22601409151ff0ce9e9ed4d230c507a8e43e2337eb9`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0921287115fad7af8f4095a0d682e7172f42a7a5bcefc930e92cb0c216ded01a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fe90511ce6e718d7c5e5d286eafbf325b05fc4145f175d58775e42e7f5f67016`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `69d3bff5c4bc522d3fb9aba624b3c8b763018d94b27ff077b1024c4919c7d03e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `73369612c30292397ec8bce252023964e7072cea2af8a9b7a0e8c472e22f253f`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `b2ea58a58536d568781790419539011cc16aa5abda722bccff467c6c8d2fecae`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3101.60 | 0.008046 |
| 2 | none / — / probable | 3484.95 | 0.008126 |
| 3 | none / — / probable | 3472.61 | 0.008266 |
| Консенсус | none / — / probable | 10059.15 | 0.024438 |

Один запуск, мс: среднее 3353.050792, min–max 3101.595917–3484.948750, σ 177.876813.

Один запуск, USD: среднее 0.008146, min–max 0.008046–0.008266, σ 0.000091.

[Журнал повторов](../../../predictions.jsonl)
