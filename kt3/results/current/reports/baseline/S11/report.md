# Диагностика сбоя агента

- Разбор `06fef526daea424289f6f8bebfdeb0ae`
- Трейс `cb48063a469b4ec0b3dc52f9b2e27d75`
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

[Сохранённые значения](../../../traces/S11.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `51d0366bbd9d0f56adb538d777349b8f73fd96ec269cc5d05fc414c4c1d1d2c5`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d7c26f19af2770d65d276a0a8ddf9596b404c977317d1d4de0c479ce44aa1b37`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fd3997c8a88afbd2fbff24ad57be58789c4ff45e8ec57e39f17510c157c73a0b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `89c187cf4ba24d681deb7d7dbae78b30fa9da9594e5e41e2595582957074f561`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `720cfe785198d02dc87dcf2aa9916bfa60334152c5a33239067218de61d0134e`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `2ac94decff97ef0806b6eb015ba78ff679815dff2c4dd8fc458f6ee50f886cd2`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.52 | 0.000000 |
| 2 | — / — / unresolved | 1.40 | 0.000000 |
| 3 | — / — / unresolved | 1.50 | 0.000000 |
| Консенсус | — / — / unresolved | 4.42 | 0.000000 |

Один запуск, мс: среднее 1.472000, min–max 1.403800–1.515600, σ 0.048845.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
