# Диагностика сбоя агента

- Разбор `682e08fb1e374371a15ac92bb66e024e`
- Трейс `4a6bc6df044a44ba9d0dcd147f4dede5`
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

[Сохранённые значения](../../../traces/V03.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `19eb8a8a7c7bc1a0275ea8d06d4c7bb71c536e572eba4a84e09d5028b8d0ff06`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e8fa94df7fe890093658dd93312b1ebfb47819a55d50b27e88280e4a4e6b2af5`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `de6b42108bff3d0bbdb2682b0f9e919d7f1a5f5baf7a7e9c614ae1f2463f3a05`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8b5bc517b4ed2fc25ef3a529077eeb81427a5e9c6a5a838f2c7aa0a8b370f7d7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `21ec4c1477e6f6e4b4df6563d75eaa450c40fb66e6f6cbb10ebb39451e7bec96`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a87d207771108c387e82297104aefc79daa8b631ba7346084eeb844c248862c5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6c24be6b033436a6e085c6d25690fa7622a6915eb65d67d0654b0b7267e4cde8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 13.56 | 0.000000 |
| 2 | — / — / unresolved | 14.09 | 0.000000 |
| 3 | — / — / unresolved | 12.68 | 0.000000 |
| Консенсус | — / — / unresolved | 40.32 | 0.000000 |

Один запуск, мс: среднее 13.441236, min–max 12.676209–14.087958, σ 0.582384.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
