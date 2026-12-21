# Диагностика сбоя агента

- Разбор `45267db5ff044b9ea45b8ba2ab4f79e7`
- Трейс `9c222454869846f0a77a5d62d87623d8`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В промпт попал другой запрос пользователя. `session.query`, `build_parse_prompt.output.query`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S55.json)

- `session.query` из `/trace/session/query` (SHA-256 `fce18dc5413e76f713e7e5f23763874629ccf7060eb53d850ce2e86b61601b88`)
- `build_parse_prompt.output.query` из `/trace/spans/build_parse_prompt/output/query` (SHA-256 `e4fea5121f59ad0f0c3092c207bd72e12b21e87790a91a88f230408a623ded5c`)
- `session.context` из `/trace/session/context` (SHA-256 `edc8b4a2ef8041b47fafef6b1e3da7850871341fac7e9f563df2ea4a24b2dc72`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `45bb60e650cfef71da590b599ecb2f3716dbcd16772b59f73846e49561fa368a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8befa9c101944a372c33bc7c16327f59821affe3ad3185ca07fdd0286d577b37`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `27ebdc9e9960a7b2214179ed0b0bec04e3a7228b8a3394cb1778d0420e7c19dc`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e6423423daf76f0e3aece7d58d68beeb38885354df7d3dfe0f91e8b4fa163749`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `158e0cbe8396c1e26842d8373b65faba25c6d5369972dedc443d274a0fd82401`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0e1c4d59ecdc8a4c2b59c1537c32e3a1beaa28da457a1a8d13597ae9fd976a96`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2094.87 | 0.000890 |
| 2 | prompt / build_parse_prompt / probable | 2286.51 | 0.000790 |
| 3 | prompt / build_parse_prompt / probable | 1964.78 | 0.000850 |
| Консенсус | prompt / build_parse_prompt / probable | 6346.15 | 0.002530 |

Один запуск, мс: среднее 2115.383986, min–max 1964.776916–2286.506292, σ 132.144123.

Один запуск, USD: среднее 0.000843, min–max 0.000790–0.000890, σ 0.000041.

[Журнал повторов](../../../predictions.jsonl)
