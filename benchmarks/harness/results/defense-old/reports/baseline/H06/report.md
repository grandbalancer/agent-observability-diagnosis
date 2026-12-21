# Диагностика сбоя агента

- Разбор `7322104e0a354e3a995bba3e8c6673e4`
- Трейс `3d81a1e6cc8244ea969535816cd62b18`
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

[Сохранённые значения](../../../traces/H06.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `2a761781e21fbe884e4d34d0f889b72599149ca00e6d86f96eefee18c446bd19`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `08ca6a0340a9e090a05712f4e8e9ba42f684e2fe0263e71f9b3532daaf01393f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9e986f2b727255a1d8355fb7528d00e298118cb12ed1c65e33887ea79fa3168a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `c3881d0b7245d91baf168f37fb74a5fd1f4971d15dfa9a5251438e8c32e67bbf`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cd1b0c69655aab57b2661cd6384f8e8cbadbf4efc752fee5fafd4df5db4806ad`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `85696f433ee5779983baea30c3f9c6e3dc7525e280f1fde5dd94a8555ceadd8b`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `93f4a68b091d8234844189d92e3a7c44c337322fccc7b4c801415ead5ba8c93d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.21 | 0.000000 |
| 2 | — / — / unresolved | 2.90 | 0.000000 |
| 3 | — / — / unresolved | 2.77 | 0.000000 |
| Консенсус | — / — / unresolved | 8.88 | 0.000000 |

Один запуск, мс: среднее 2.959736, min–max 2.768250–3.208375, σ 0.184169.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
