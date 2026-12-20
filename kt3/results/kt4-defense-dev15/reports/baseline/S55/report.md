# Диагностика сбоя агента

- Разбор `5cc67453a7664d94be1ab897523b9231`
- Трейс `9c222454869846f0a77a5d62d87623d8`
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

[Сохранённые значения](../../../traces/S55.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `81c46c2505f7519385521967c0ff1b4aede469a88854f8a70b3af7e049bddce9`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `45bb60e650cfef71da590b599ecb2f3716dbcd16772b59f73846e49561fa368a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8befa9c101944a372c33bc7c16327f59821affe3ad3185ca07fdd0286d577b37`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `27ebdc9e9960a7b2214179ed0b0bec04e3a7228b8a3394cb1778d0420e7c19dc`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e6423423daf76f0e3aece7d58d68beeb38885354df7d3dfe0f91e8b4fa163749`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `158e0cbe8396c1e26842d8373b65faba25c6d5369972dedc443d274a0fd82401`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0e1c4d59ecdc8a4c2b59c1537c32e3a1beaa28da457a1a8d13597ae9fd976a96`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.43 | 0.000000 |
| 2 | — / — / unresolved | 4.32 | 0.000000 |
| 3 | — / — / unresolved | 3.87 | 0.000000 |
| Консенсус | — / — / unresolved | 12.63 | 0.000000 |

Один запуск, мс: среднее 4.208403, min–max 3.869292–4.434625, σ 0.244211.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
