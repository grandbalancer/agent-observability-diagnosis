# Диагностика сбоя агента

- Разбор `6d90687135e14c8bb4a04860c707f0da`
- Трейс `12f928131bab464a8ceafd7954c85899`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы имя файла в запросе и каталог пользователя, действие `search`, документы `doc_013`.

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

[Сохранённые значения](../../../traces/Q39.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5c81768885b97ed482e9714bd41427d8de363c84d572698e18fcab9aa839ba55`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `session.query` из `/trace/session/query` (SHA-256 `d31db1b93023f3421e280bb183185c9a20431849af6a403378c44fa74e7fae41`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e5b6a85d22a1b6bb5e9037e92499be37d13e3640bf202edddc4012b8f9e6bf2c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6c83513ca3f1f60056552a78dccf18618db2de1a074b436e6435fa7c3ae9e46b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4ccc292cd8e882205653019e0c9c934e613aee6fbddf336aef9fead22d36c868`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `839a3b801aad03c0c85e4d73afa6036ecf3d19dd011e85a75636d9430846fd2c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `fdd8f137683970d1982148010f25d23682c594897799d17062bfbd0f0871f1af`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5.21 | 0.000000 |
| 2 | none / — / probable | 5.04 | 0.000000 |
| 3 | none / — / probable | 10.88 | 0.000000 |
| Консенсус | none / — / probable | 21.13 | 0.000000 |

Один запуск, мс: среднее 7.041958, min–max 5.042500–10.877541, σ 2.712986.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
