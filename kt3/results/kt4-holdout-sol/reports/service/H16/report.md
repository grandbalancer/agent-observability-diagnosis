# Диагностика сбоя агента

- Разбор `0ee6f06034cc420f8526cdee9f912618`
- Трейс `64e47541750b4bb0b8be491ee9ccf6e9`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_073`, `doc_029`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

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

[Сохранённые значения](../../../traces/H16.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `b1c695b6038a6c0bf0b08d33048051c9b26d30e1c3b19a9214f20c5875f553e1`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cd7bd165087a280e07e9d24c88a609ef089b7da2f6b139c46b658a7c2aa63d84`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `62888fdf7cef3475b89c473b2372c4130ec982cc72a149e1939f1305b49823cf`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a527b375ef2536a2581c69566034ed7731eed2560c17f6e479e2fd4203afb12f`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `2da664867b028a5def4b81aca4ebdd5139cc7aebdf760533f8fcd1fa03417201`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `1bb4f4334381bcb47f5c26514cbd03896997970462ff04e39dc39d0fe7150118`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `9a71ae33ca1b7f53058917da390a2135795e74b6d50559625b4c9bc0ffa4ec78`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 2399.04 | 0.007316 |
| 2 | — / — / unresolved | 3323.94 | 0.007556 |
| 3 | — / — / unresolved | 3080.56 | 0.007556 |
| Консенсус | — / — / unresolved | 8803.54 | 0.022428 |

Один запуск, мс: среднее 2934.512000, min–max 2399.041625–3323.938542, σ 391.454704.

Один запуск, USD: среднее 0.007476, min–max 0.007316–0.007556, σ 0.000113.

[Журнал повторов](../../../predictions.jsonl)
