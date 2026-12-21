# Диагностика сбоя агента

- Разбор `d5b0bee4b92a4850b1acbb85b94932b1`
- Трейс `f1872b53803f4f0ab2c96032405d5f2d`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | В промпте ответа потерялся флаг дополнительных результатов. `search_documents.output.has_more`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `d5b0bee4b92a4850b1acbb85b94932b1`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S09.json)

- `search_documents.output.has_more` — `/trace/spans/search_documents/output/has_more` (SHA-256 `b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `4a60470bb33333d954c66d84acf489f9f22c5049f358e413dd71f9417ceac0a7`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `72c77f9132b58416165a0bad2f666d7fb0da6df5d501732b64ce318d2ac16b10`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `423d338cef12da990d301deaa3eefe9a8d4c991e2a1f05d676fd5c62bfcbc5c9`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `fc6850874ba463d08cbe76bd922c24dc55b39f89ee9061c978bab7527640ae23`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `16385e0faee0c80e7906145b066db004e56ead66f6adac4db30bcc3a07f4dc2b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ea5a002789d993f8bf0f63cf983499b194f713a42defa4fab63cef1517c5ef51`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1310.11 | 0.000600 |
| 2 | prompt / build_answer_prompt / confirmed | 1428.89 | 0.000600 |
| 3 | prompt / build_answer_prompt / confirmed | 2297.37 | 0.000600 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5036.37 | 0.001800 |

Один запуск, мс: среднее 1678.790264, min–max 1310.110625–2297.366375, σ 440.079284.

Один запуск, USD: среднее 0.000600, min–max 0.000600–0.000600, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
