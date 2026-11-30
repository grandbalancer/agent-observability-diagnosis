# Диагностика сбоя агента

- Разбор `d29d94c3cec54981b2fc61970cf69318`
- Трейс `d321064b99614b85bc9d27825e789c10`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S27.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `606582279411bb3acb1363e49bd591ed9d7a7152bcc2b250ec85e40e44f6fd37`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `55f1b18170f83714227cd3a1562f6e961a6c2cb4787cc01447b7902b2616949d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `65f8ad64814a37ec6650afad259927f48505387ee946973d80bbdf611a7477ae`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `e7075bbcee4b786863ee058248fbe40d02c423fbade6eb1b7194760fd32bfbd2`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `cc43917f3dd1e9049be94e4b117ec7f15fb114de352d2cd2889aa4be188bf2f5`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b232c7bf658f991ab0a4debe566b485a6b9652a1b7b0bb006ed2fac8b76574ef`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `be4f2ebb06dfcf86d380b4093a7a0bf12440dc669b5e93d112e1a5a10350430c`)

[Журнал повторов](../../../predictions.jsonl)
