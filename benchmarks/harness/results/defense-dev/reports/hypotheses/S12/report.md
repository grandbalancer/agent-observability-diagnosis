# Диагностика сбоя агента

- Разбор `0a699cc2c63042809b10daf71fd26f24`
- Трейс `765990a5914f47299c3490705723df60`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-25'}}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.filters`, `build_parse_prompt.output`, `parse_query.input` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S12.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `af6c244e84082c0465ba9c9a586ec204e93ea9e83ce3665bd00eeaf39b349536`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `1077e0d3ac9fc41c7fa850d7fd1309f4920a0443c4fb3fbb55f99e723c37c61f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `4b5a15630924e82400131543d141a845128b2a3693b2350f17a6d893f4f44b27`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `4b5a15630924e82400131543d141a845128b2a3693b2350f17a6d893f4f44b27`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f0386890d78666d255a90f3445be8ac666bd8c3ea789da479c8c90cfd0a7d888`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6ee8dbeeeb4d1d9f09be797a24bc0a6b8a63af927e759ca686dacf0ac0da0987`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `41330a9a537365cf786492c98ddb17a2a7d37b187c4bf93eed4b5d45b4287b7d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ba85659079608293aa7c5c945282b8d78bd4c32e2ea21bbce1805f842825ce17`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ab442cfbfc3f6684ea394aed06876ae169c7779c36516fca80de7f36bade78fb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1739.88 | 0.000768 |
| 2 | model / parse_query / probable | 1099.90 | 0.000558 |
| 3 | model / parse_query / probable | 1775.90 | 0.000768 |
| Консенсус | model / parse_query / probable | 4615.68 | 0.002094 |

Один запуск, мс: среднее 1538.560833, min–max 1099.900875–1775.899292, σ 310.527749.

Один запуск, USD: среднее 0.000698, min–max 0.000558–0.000768, σ 0.000099.

[Журнал повторов](../../../predictions.jsonl)
