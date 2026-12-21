# Диагностика сбоя агента

- Разбор `1080428bcc6f46d78826e03152de7f3a`
- Трейс `daeeb7a38e8c48f994a9c8a3571313df`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H22.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `da42c6d0c16f4af2b348cc868627d5c51b9f2934559a2a288caae0b9d6891ad0`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cb7037188ffc8ea221cdcf106b587f5abdc4d91e28e300c0b07dc637d49734f4`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0acf8f5cfb2ff807c59023e82a3e2425ef6af13c2c1c71a567b319ce9e0ad008`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `dae492b34564c7cc4fd09bbef374a3b5b35a475667f7badaa033840acfe101d3`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2c7187335305849e0b95193c91050dd33effb2b982fa93c777e14439dd88904f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5b4ab387b7477368ce2f862f673dd2525398aac646234a52a3900b7ac3997047`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `5fba66c87651e75e950bbfe5f0f5c3019bcb0196b20e1d290a94afa7bdef88b7`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `1720d2a0ecac55f7f7720eacb4f89b98f79748eb0206fe67bfebb988ff1530d7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 1873.36 | 0.000864 |
| 2 | prompt / build_answer_prompt / probable | 1726.97 | 0.000824 |
| 3 | prompt / build_answer_prompt / probable | 3545.73 | 0.000854 |
| Консенсус | prompt / build_answer_prompt / probable | 7146.06 | 0.002542 |

Один запуск, мс: среднее 2382.018375, min–max 1726.966042–3545.733750, σ 825.038408.

Один запуск, USD: среднее 0.000847, min–max 0.000824–0.000864, σ 0.000017.

[Журнал повторов](../../../predictions.jsonl)
