# Диагностика сбоя агента

- Разбор `e79864048b7745aa85c4a384998b9e94`
- Трейс `9e5f971b1ab949f4a54279eab5961e5f`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx', 'uploaded_at': {'gte': '2026-10-18'}}`.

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

[Сохранённые значения](../../../traces/S48.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `9e831e6486129f408ba2e1a8cc72de4d531fc4d0d90c8f5383c929152e6a614a`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `4b7c99afc926d96725251881372323bf4d61ff7b833ad4c092eb25e7da4aa129`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `8bb2e1b81b2c4d38230adf300c54e0662aa4f22bf31e17fbc6a770ed90ff9cbe`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `8bb2e1b81b2c4d38230adf300c54e0662aa4f22bf31e17fbc6a770ed90ff9cbe`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c62e23e2d172c5768bf0594dbb8b3af643d0ec3c70ac16c5489ef4d15c80791b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1521.45 | 0.000738 |
| 2 | model / parse_query / probable | 1851.60 | 0.000858 |
| 3 | model / parse_query / probable | 1529.75 | 0.000758 |
| Консенсус | model / parse_query / probable | 4902.80 | 0.002354 |

Один запуск, мс: среднее 1634.267861, min–max 1521.451667–1851.598667, σ 153.713453.

Один запуск, USD: среднее 0.000785, min–max 0.000738–0.000858, σ 0.000052.

[Журнал повторов](../../../predictions.jsonl)
