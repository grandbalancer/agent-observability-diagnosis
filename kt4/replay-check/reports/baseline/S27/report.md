# Диагностика сбоя агента

- Разбор `46f3e8081feb447e9398ec44039fcf81`
- Трейс `5755f0ef8ceb472fbf47370fda5f0b14`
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

[Сохранённые значения](../../../traces/S27.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `606582279411bb3acb1363e49bd591ed9d7a7152bcc2b250ec85e40e44f6fd37`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `55f1b18170f83714227cd3a1562f6e961a6c2cb4787cc01447b7902b2616949d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `65f8ad64814a37ec6650afad259927f48505387ee946973d80bbdf611a7477ae`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `e7075bbcee4b786863ee058248fbe40d02c423fbade6eb1b7194760fd32bfbd2`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `cc43917f3dd1e9049be94e4b117ec7f15fb114de352d2cd2889aa4be188bf2f5`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b232c7bf658f991ab0a4debe566b485a6b9652a1b7b0bb006ed2fac8b76574ef`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `be4f2ebb06dfcf86d380b4093a7a0bf12440dc669b5e93d112e1a5a10350430c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.35 | 0.000000 |
| 2 | — / — / unresolved | 1.18 | 0.000000 |
| 3 | — / — / unresolved | 1.19 | 0.000000 |
| Консенсус | — / — / unresolved | 3.72 | 0.000000 |

Один запуск, мс: среднее 1.238986, min–max 1.180500–1.351000, σ 0.079232.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
