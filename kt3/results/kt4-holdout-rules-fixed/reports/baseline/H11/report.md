# Диагностика сбоя агента

- Разбор `4970d7cec86a43d79245ff7c09e055b9`
- Трейс `ac8059d326154a2fa89cd1337fc6143b`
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

[Сохранённые значения](../../../traces/H11.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `b8cee6d9376207994ac9c89691cd9224ea523625ed4a54b702b111ebf4c4aa66`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e6d4189c24ce6c4b7adbdcbcf94374408d93be3dac8caf62192d0b09dbe35b54`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 13.29 | 0.000000 |
| 2 | — / — / unresolved | 1.13 | 0.000000 |
| 3 | — / — / unresolved | 1.11 | 0.000000 |
| Консенсус | — / — / unresolved | 15.53 | 0.000000 |

Один запуск, мс: среднее 5.177930, min–max 1.112541–13.293084, σ 5.738284.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
