# Диагностика сбоя агента

- Разбор `9acbe247bb35478f9cff61eef875deb6`
- Трейс `cf07151ddeeb4a2ca6719d5a742d05e5`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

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

[Сохранённые значения](../../../traces/S10.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `16e35f49eacf6ba91bc693a6139c9c6c6b42e79c95a4c51c0001bbe4f12d5fec`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2e1b6addd6485c1a2eadefe611dc99c977d1de575d8dad5309e71d85cb20f4f4`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e4e515e55a1d4773595c8a89c208e473e7df7181edfb5fef654f48ef6f6e2b99`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `ddecf7b886171cd502031043226b7122fc1f92fa05b194fc33eecc7fa9b12c92`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `7f5f882891c16f5e7270f3ffb4dfee97d498d961d3bc049a2fc78f08dadca997`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `055cfcd867a7e2e0a692f2213a9fc1839aee6aa03623bfed5a2c60a871c1c70d`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2ab439dbd612b95042c5d24ac109068f3e6b97ad3f7f956d2f50f86570bc8292`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 20.72 | 0.000000 |
| 2 | — / — / unresolved | 1.42 | 0.000000 |
| 3 | — / — / unresolved | 1.38 | 0.000000 |
| Консенсус | — / — / unresolved | 23.52 | 0.000000 |

Один запуск, мс: среднее 7.839917, min–max 1.376333–20.718917, σ 9.106850.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
