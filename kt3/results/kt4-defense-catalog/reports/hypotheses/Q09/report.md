# Диагностика сбоя агента

- Разбор `775edfab8d2849e2b979cf0dfa1191e7`
- Трейс `b9ca54f6541e4541b90421cfd5d8785a`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_077`, фильтры `{'source_type': 'url'}`.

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

[Сохранённые значения](../../../traces/Q09.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `38d80b53c7e7b3b7041beb094b97aa4e1aabacfef30712222f0e499e58f95ada`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e9cda45fd15484fe0a65f33a3a5f9ff95ec5ca42d7eab48e4c12e2f2dc78e041`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `bcfe66f89e9874d2898d07d809600b29b48a543ae69e92679f1d9fae842d83b6`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `53d33a5cdd30c96de8c16634ae8be1d22b898739941fcc216592d788cc05909d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `60bcac74d99dc736cca0dab7b2cd91195bd928ffc7fa02a35186165f4765307f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `0bf3f8416bb52d8a432511c42c0d0c32f537adae711f4ebd54ebc93d6c3f7dcb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `fcab212d91ffdbfa9c5843fd2dfadec136bf1e206bcaef61f729210e1f9343ee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5103.41 | 0.007972 |
| 2 | none / — / probable | 7544.38 | 0.007822 |
| 3 | none / — / probable | 5099.43 | 0.007912 |
| Консенсус | none / — / probable | 17747.21 | 0.023706 |

Один запуск, мс: среднее 5915.737111, min–max 5099.425791–7544.376792, σ 1151.623310.

Один запуск, USD: среднее 0.007902, min–max 0.007822–0.007972, σ 0.000062.

[Журнал повторов](../../../predictions.jsonl)
