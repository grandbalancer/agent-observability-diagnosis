# Диагностика сбоя агента

- Разбор `6ba384f2de7548eba24065a34783aaa5`
- Трейс `f276364a07c745afa2a56cb9177dfd95`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — явные ограничения запроса; фильтры `{'source_type': 'url'}`.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S09.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `a4c75bf147a3df0a5696b8403b9daaac85aaf72585c35b1249f9b3bfe5a8f4ba`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `fc6850874ba463d08cbe76bd922c24dc55b39f89ee9061c978bab7527640ae23`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `16385e0faee0c80e7906145b066db004e56ead66f6adac4db30bcc3a07f4dc2b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `71f79a163dbdc23380397f04a26e84ae2a721a5ef736b5f86a6f1cccea88d1a6`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `72c77f9132b58416165a0bad2f666d7fb0da6df5d501732b64ce318d2ac16b10`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `4a60470bb33333d954c66d84acf489f9f22c5049f358e413dd71f9417ceac0a7`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ea5a002789d993f8bf0f63cf983499b194f713a42defa4fab63cef1517c5ef51`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.72 | 0.000000 |
| 2 | — / — / unresolved | 0.51 | 0.000000 |
| 3 | — / — / unresolved | 0.49 | 0.000000 |
| Консенсус | — / — / unresolved | 1.72 | 0.000000 |

Один запуск, мс: среднее 0.572472, min–max 0.494000–0.715000, σ 0.100954.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
