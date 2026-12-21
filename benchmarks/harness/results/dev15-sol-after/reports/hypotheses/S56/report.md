# Диагностика сбоя агента

- Разбор `7df94dba908d4542a01ec2ec007f768e`
- Трейс `bf45cd52cc4c44ecb37512286e11d9a4`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_019`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S56.json)

- `session.query` — `/trace/session/query` (SHA-256 `165354ac90b370df84689275c83d0fb8ea90689e2f01363a0bf941e410e87bdd`)
- `build_parse_prompt.output.query` — `/trace/spans/build_parse_prompt/output/query` (SHA-256 `d1b1c48ffb751c08c914d964e247c4095e84f1ba30aed1731e3387cd61e4f670`)
- `session.context` — `/trace/session/context` (SHA-256 `906c8da77ff8eeabcddff492d8ccbb38512f250cce271e0aecf1fabdb1c046a3`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `657c0317b167af0d48bbdcb9300e528bfa88f77d591537f4adb421efe713d839`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fe2cf8f7ad0596571b08d329c002bdc96d7edefee49d668520be7a7396b99a00`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1751.27 | 0.000606 |
| 2 | prompt / build_parse_prompt / probable | 1855.37 | 0.000606 |
| 3 | prompt / build_parse_prompt / probable | 1887.28 | 0.000606 |
| Консенсус | prompt / build_parse_prompt / probable | 5493.92 | 0.001818 |

Один запуск, мс: среднее 1831.306514, min–max 1751.270417–1887.281541, σ 58.074422.

Один запуск, USD: среднее 0.000606, min–max 0.000606–0.000606, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
