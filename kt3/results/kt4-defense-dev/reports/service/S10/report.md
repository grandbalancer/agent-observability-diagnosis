# Диагностика сбоя агента

- Разбор `f2826ff3acf44d3ebd3e023e338939cd`
- Трейс `c848e9077e114e9dad8ef2abb5a44ff5`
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
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. Системная часть промпта ответа расходится с закреплённым шаблоном. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data`, `search_documents.output.results[doc_034].snippet`, `search_documents.output.results[doc_049].snippet`, `search_documents.output.results[doc_055].snippet`, `build_answer_prompt.output.system`, `git:prompts/answer.md` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.012 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S10.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `16e35f49eacf6ba91bc693a6139c9c6c6b42e79c95a4c51c0001bbe4f12d5fec`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `055cfcd867a7e2e0a692f2213a9fc1839aee6aa03623bfed5a2c60a871c1c70d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `6e7296e80362e412731bc53a7fa2b29b32f08d563a6bd75ae6f34115ef91e190`)
- `search_documents.output.results[doc_034].snippet` из `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `7d839069388cb9e066c01921c0bf936f1ab2e645c1a172a9a5041b18bbc1be3a`)
- `search_documents.output.results[doc_049].snippet` из `/trace/spans/search_documents/output/results/1/snippet` (SHA-256 `51f6663b7d1095f1ab294272a780a2ee2b36e983b6beb4803dfc046e4ae96f22`)
- `search_documents.output.results[doc_055].snippet` из `/trace/spans/search_documents/output/results/2/snippet` (SHA-256 `6b3bd318e4b4bc6180504853d8bd90276fe071517f00e3028c439ed48573d225`)
- `build_answer_prompt.output.system` из `/trace/spans/build_answer_prompt/output/system` (SHA-256 `77a29c433d77d2f52f4633bec8eadae0e918c7b697e536799a2723d0bbd87e74`)
- `git:prompts/answer.md` из `/code_reference/answer_template` (SHA-256 `e4ba0cc841d812bc0c9b51d303f3026c61cfb1a44616770779c02435fe833070`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2ab439dbd612b95042c5d24ac109068f3e6b97ad3f7f956d2f50f86570bc8292`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 2444.48 | 0.000840 |
| 2 | prompt / build_answer_prompt / confirmed | 1912.52 | 0.000960 |
| 3 | prompt / build_answer_prompt / confirmed | 1988.99 | 0.000840 |
| Консенсус | prompt / build_answer_prompt / confirmed | 6346.00 | 0.002640 |

Один запуск, мс: среднее 2115.333556, min–max 1912.524250–2444.482542, σ 234.827869.

Один запуск, USD: среднее 0.000880, min–max 0.000840–0.000960, σ 0.000057.

[Журнал повторов](../../../predictions.jsonl)
