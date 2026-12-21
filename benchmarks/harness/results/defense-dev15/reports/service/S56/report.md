# Диагностика сбоя агента

- Разбор `ddaee061c0ec42ca8065a5489052cbf7`
- Трейс `df5adb281ea14d4f8c0916eb5abe141d`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_019`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.006 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S56.json)

- `session.query` из `/trace/session/query` (SHA-256 `165354ac90b370df84689275c83d0fb8ea90689e2f01363a0bf941e410e87bdd`)
- `build_parse_prompt.output.query` из `/trace/spans/build_parse_prompt/output/query` (SHA-256 `d1b1c48ffb751c08c914d964e247c4095e84f1ba30aed1731e3387cd61e4f670`)
- `session.context` из `/trace/session/context` (SHA-256 `906c8da77ff8eeabcddff492d8ccbb38512f250cce271e0aecf1fabdb1c046a3`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `657c0317b167af0d48bbdcb9300e528bfa88f77d591537f4adb421efe713d839`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fe2cf8f7ad0596571b08d329c002bdc96d7edefee49d668520be7a7396b99a00`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1787.68 | 0.000876 |
| 2 | prompt / build_parse_prompt / confirmed | 2249.39 | 0.001036 |
| 3 | prompt / build_parse_prompt / confirmed | 1645.06 | 0.000786 |
| Консенсус | prompt / build_parse_prompt / confirmed | 5682.13 | 0.002698 |

Один запуск, мс: среднее 1894.044097, min–max 1645.061583–2249.391458, σ 257.926036.

Один запуск, USD: среднее 0.000899, min–max 0.000786–0.001036, σ 0.000103.

[Журнал повторов](../../../predictions.jsonl)
