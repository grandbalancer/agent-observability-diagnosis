# Диагностика сбоя агента

- Разбор `4eb3de9160c742a48f09c6380dae7165`
- Трейс `f61fdde84dba4114b25e1e2570059a97`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q24.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `9d0765fe792b33d9e58e14b02e55ece4ee32ea9151f758659cee121096ff590b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6dc27db33efdf06417cc5fe79d9c12514a8ac1dc18573effc1f76a075b4c2584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b6b9c384092c217321c080f9bfa858be4335208884a0e451e0aff05567ac7fc0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8e6aff9678bff66b2f0d150da782e084b3d8cb4bd303a43e81f9965f34da1a46`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e08278209176b51bdfc091e34d9a7f46842b2d9825395e7ad4685b48b7cebf7a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ec8d7194f68ba2cb1383a531fd7916e56a36b31331144d3ebc1d00747aeccb2a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f1f844bbac784535559b88ab78b3b4ff8b65eb946db09299edacfa4892c14fb4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 5.33 | 0.000000 |
| 2 | — / — / unresolved | 4.35 | 0.000000 |
| 3 | — / — / unresolved | 4.61 | 0.000000 |
| Консенсус | — / — / unresolved | 14.29 | 0.000000 |

Один запуск, мс: среднее 4.763514, min–max 4.349333–5.333958, σ 0.416882.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
