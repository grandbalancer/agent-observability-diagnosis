# Диагностика сбоя агента

- Разбор `3d802730a35649c59a5c04be42c7799f`
- Трейс `dac15479762249448146b8bc7d0f9489`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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

[Сохранённые значения](../../../traces/Q44.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `7cea9ec5aeba288d208171d7c9c66895779c3b4657eb3ae21080f576251e70c8`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `fb22ceee0e058b4de8add6a1684f9aaf337f9c48e83d06c200b39472993c759e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `22458c1f3a63f78c0b956b48287a3eba56256863518d5b2624c80110d7225bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `e766f636195eab0e27212b6ab5beb3a6b7a79d5894b1dce4bcc115b7a371abf3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `8885eb41a2a170afe7567e3e3aa68e4cf6090635d59d2223f0d4ff1bc570d3dd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `56a3a44b534b432404cd44dcf466d1acaa9b76ece7df2bcb3553f4a0e465864a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `633d61462ace36c2a5d453d6f9551a7e6bbe201f4f713b332cd2e52812ae49fd`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 15.64 | 0.000000 |
| 2 | — / — / unresolved | 16.04 | 0.000000 |
| 3 | — / — / unresolved | 14.54 | 0.000000 |
| Консенсус | — / — / unresolved | 46.22 | 0.000000 |

Один запуск, мс: среднее 15.407430, min–max 14.544083–16.036708, σ 0.631440.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
