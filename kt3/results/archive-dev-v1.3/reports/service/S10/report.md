# Диагностика сбоя агента

- Разбор `2b1779556a1749d0b2db3885aa7a5d70`
- Трейс `a48fb9b918e54796a2078139562704c9`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. Системная часть промпта ответа расходится с закреплённым шаблоном. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output.results[doc_034].snippet`, `search_documents.output.results[doc_049].snippet`, `search_documents.output.results[doc_055].snippet` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S10.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `16e35f49eacf6ba91bc693a6139c9c6c6b42e79c95a4c51c0001bbe4f12d5fec`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `055cfcd867a7e2e0a692f2213a9fc1839aee6aa03623bfed5a2c60a871c1c70d`)
- `search_documents.output.results[doc_034].snippet` — `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `7d839069388cb9e066c01921c0bf936f1ab2e645c1a172a9a5041b18bbc1be3a`)
- `search_documents.output.results[doc_049].snippet` — `/trace/spans/search_documents/output/results/1/snippet` (SHA-256 `51f6663b7d1095f1ab294272a780a2ee2b36e983b6beb4803dfc046e4ae96f22`)
- `search_documents.output.results[doc_055].snippet` — `/trace/spans/search_documents/output/results/2/snippet` (SHA-256 `6b3bd318e4b4bc6180504853d8bd90276fe071517f00e3028c439ed48573d225`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2ab439dbd612b95042c5d24ac109068f3e6b97ad3f7f956d2f50f86570bc8292`)

[Журнал повторов](../../../predictions.jsonl)
