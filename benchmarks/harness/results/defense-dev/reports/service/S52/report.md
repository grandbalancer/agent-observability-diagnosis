# Диагностика сбоя агента

- Разбор `bc9c60cdae6243a8a1bdc8bf0550e64a`
- Трейс `bfa79387cbda487793b66ae1f89f6e7c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче повторяется идентификатор документа. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S52.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `6497e46d5bc89c724eb7234410cde72561ed188bc86178391609be6e3541dd48`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c284015373b4c87a331ad71c33a3bda380c360f1fcdee62599e1906ebd665ee8`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c4b822d43747b4ab6ebd86618d216fd6fdbd1e2d06a266da010d2676fea2a5db`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `157ca41f2a3adac963af708e67b18088b4a72272779541684451eafcd70482ae`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `02b9b2e7135c92d723e2bbc7c2c49c7c9310a4c8e6556402b90d6ddb76414f2d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `3d3cf0cf617ac1ece3f9657a7b0b7937aa8c955a9a23f43daa315907b7c01779`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `505591490542fd4bfef08eea8612638ecabf7b1fe2fe7951be02d35ac7a09d84`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2822.41 | 0.000752 |
| 2 | tool / search_documents / confirmed | 1876.35 | 0.000712 |
| 3 | tool / search_documents / confirmed | 1876.24 | 0.000552 |
| Консенсус | tool / search_documents / confirmed | 6575.00 | 0.002016 |

Один запуск, мс: среднее 2191.668139, min–max 1876.241834–2822.409458, σ 446.001466.

Один запуск, USD: среднее 0.000672, min–max 0.000552–0.000752, σ 0.000086.

[Журнал повторов](../../../predictions.jsonl)
