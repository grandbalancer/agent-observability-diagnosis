# Диагностика сбоя агента

- Разбор `c9b9635de154438f89873433c60f3513`
- Трейс `a2c83ec53f544fc786b1faebf0c259c8`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы совпадение по названию и тексту одного файла, документы `doc_077`, фильтры `{'source_type': 'url'}`.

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
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e9cda45fd15484fe0a65f33a3a5f9ff95ec5ca42d7eab48e4c12e2f2dc78e041`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `bcfe66f89e9874d2898d07d809600b29b48a543ae69e92679f1d9fae842d83b6`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `53d33a5cdd30c96de8c16634ae8be1d22b898739941fcc216592d788cc05909d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `60bcac74d99dc736cca0dab7b2cd91195bd928ffc7fa02a35186165f4765307f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `0bf3f8416bb52d8a432511c42c0d0c32f537adae711f4ebd54ebc93d6c3f7dcb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `fcab212d91ffdbfa9c5843fd2dfadec136bf1e206bcaef61f729210e1f9343ee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 2.90 | 0.000000 |
| 2 | — / — / unresolved | 2.69 | 0.000000 |
| 3 | — / — / unresolved | 2.26 | 0.000000 |
| Консенсус | — / — / unresolved | 7.86 | 0.000000 |

Один запуск, мс: среднее 2.618528, min–max 2.258792–2.903625, σ 0.268490.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
