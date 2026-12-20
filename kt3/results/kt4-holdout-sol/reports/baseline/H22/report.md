# Диагностика сбоя агента

- Разбор `94f1b80a5f5a4384a7d7465c9a1084df`
- Трейс `59283ff95fb6447285b8168872358954`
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

[Сохранённые значения](../../../traces/H22.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `da42c6d0c16f4af2b348cc868627d5c51b9f2934559a2a288caae0b9d6891ad0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2c7187335305849e0b95193c91050dd33effb2b982fa93c777e14439dd88904f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5b4ab387b7477368ce2f862f673dd2525398aac646234a52a3900b7ac3997047`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `5fba66c87651e75e950bbfe5f0f5c3019bcb0196b20e1d290a94afa7bdef88b7`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `0acf8f5cfb2ff807c59023e82a3e2425ef6af13c2c1c71a567b319ce9e0ad008`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `cb7037188ffc8ea221cdcf106b587f5abdc4d91e28e300c0b07dc637d49734f4`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `1720d2a0ecac55f7f7720eacb4f89b98f79748eb0206fe67bfebb988ff1530d7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.99 | 0.000000 |
| 2 | — / — / unresolved | 1.83 | 0.000000 |
| 3 | — / — / unresolved | 1.77 | 0.000000 |
| Консенсус | — / — / unresolved | 5.59 | 0.000000 |

Один запуск, мс: среднее 1.864806, min–max 1.773959–1.989833, σ 0.091384.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
