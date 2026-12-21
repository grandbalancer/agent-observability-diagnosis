# Диагностика сбоя агента

- Разбор `0a5b14c0070c499bbee93af9205205fc`
- Трейс `93c0a3956f1e4569bb2e89e45b3ea83b`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_006`.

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

[Сохранённые значения](../../../traces/S62.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `d1b09891f4d51619dbe61403c7d457ff9534257cf32ddbb14317034a0bfc6370`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ddb698590f405788bdfc91153d778d48be7529b63d64b15f1b6005e4de6638`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `3d4f7b5861766c1ed9d6e600d5471729cf77555481d7d9682e38b167c9807fa8`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `02d56dac7466939ac1d35aa0d9be77c5a85820b1a0411f3b66a5a3ab7c048c4e`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `20208fee563e39d9ad9bfa1b1d5afded531c3e7a368dadf5c791eecbffae6117`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `532b491a8ea4cd5b6947d9b0567bbfdf59156de68d77d85783abbb61a01ba6e0`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `b746f376566c17459f54c0b8a38e7406186774112497552d3d974cd6ae2866a6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.43 | 0.000000 |
| 2 | — / — / unresolved | 1.17 | 0.000000 |
| 3 | — / — / unresolved | 1.15 | 0.000000 |
| Консенсус | — / — / unresolved | 3.75 | 0.000000 |

Один запуск, мс: среднее 1.251389, min–max 1.150750–1.429208, σ 0.126101.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
