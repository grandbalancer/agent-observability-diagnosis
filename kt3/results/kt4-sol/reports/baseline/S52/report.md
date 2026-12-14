# Диагностика сбоя агента

- Разбор `342fcb1a0fa04aba819c76658c510f04`
- Трейс `137a3f3884e846a3997d1abc5d6ad368`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | В выдаче повторяется идентификатор документа. `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S52.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `6497e46d5bc89c724eb7234410cde72561ed188bc86178391609be6e3541dd48`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c284015373b4c87a331ad71c33a3bda380c360f1fcdee62599e1906ebd665ee8`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `c4b822d43747b4ab6ebd86618d216fd6fdbd1e2d06a266da010d2676fea2a5db`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `157ca41f2a3adac963af708e67b18088b4a72272779541684451eafcd70482ae`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `02b9b2e7135c92d723e2bbc7c2c49c7c9310a4c8e6556402b90d6ddb76414f2d`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3d3cf0cf617ac1ece3f9657a7b0b7937aa8c955a9a23f43daa315907b7c01779`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `505591490542fd4bfef08eea8612638ecabf7b1fe2fe7951be02d35ac7a09d84`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1.03 | 0.000000 |
| 2 | tool / search_documents / probable | 1.02 | 0.000000 |
| 3 | tool / search_documents / probable | 0.90 | 0.000000 |
| Консенсус | tool / search_documents / probable | 2.95 | 0.000000 |

Один запуск, мс: среднее 0.983041, min–max 0.901291–1.031041, σ 0.058098.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
