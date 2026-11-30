# Диагностика сбоя агента

- Разбор `77d8f42f45ef4b0d92559b724798b4fe`
- Трейс `90dd768d69e54f2588f1a843b5fec662`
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

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S52.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `6497e46d5bc89c724eb7234410cde72561ed188bc86178391609be6e3541dd48`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c284015373b4c87a331ad71c33a3bda380c360f1fcdee62599e1906ebd665ee8`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `c4b822d43747b4ab6ebd86618d216fd6fdbd1e2d06a266da010d2676fea2a5db`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `157ca41f2a3adac963af708e67b18088b4a72272779541684451eafcd70482ae`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3d3cf0cf617ac1ece3f9657a7b0b7937aa8c955a9a23f43daa315907b7c01779`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `505591490542fd4bfef08eea8612638ecabf7b1fe2fe7951be02d35ac7a09d84`)

[Журнал повторов](../../../predictions.jsonl)
