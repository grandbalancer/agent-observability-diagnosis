# Диагностика сбоя агента

- Разбор `e8066667304d4782b80b17aab109813d`
- Трейс `ba7730bdba2d4df8ab2eca9a94168e04`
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

[Сохранённые значения](../../../traces/S27.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `606582279411bb3acb1363e49bd591ed9d7a7152bcc2b250ec85e40e44f6fd37`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `55f1b18170f83714227cd3a1562f6e961a6c2cb4787cc01447b7902b2616949d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `65f8ad64814a37ec6650afad259927f48505387ee946973d80bbdf611a7477ae`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `e7075bbcee4b786863ee058248fbe40d02c423fbade6eb1b7194760fd32bfbd2`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cc43917f3dd1e9049be94e4b117ec7f15fb114de352d2cd2889aa4be188bf2f5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b232c7bf658f991ab0a4debe566b485a6b9652a1b7b0bb006ed2fac8b76574ef`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `be4f2ebb06dfcf86d380b4093a7a0bf12440dc669b5e93d112e1a5a10350430c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 11.72 | 0.000000 |
| 2 | — / — / unresolved | 10.86 | 0.000000 |
| 3 | — / — / unresolved | 11.28 | 0.000000 |
| Консенсус | — / — / unresolved | 33.87 | 0.000000 |

Один запуск, мс: среднее 11.289792, min–max 10.864459–11.721875, σ 0.350071.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
