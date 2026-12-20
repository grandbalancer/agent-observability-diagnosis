# Диагностика сбоя агента

- Разбор `1542977b15db49ac9c6661a75ce248ef`
- Трейс `e9fc4b246dc74aa7820f9d27e99fc3b4`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.024 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H13.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `8986f6f6dda67d0a1800dab0809352baace33e2dbd2110c0ee6daf2f3c9b744c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd4b3fc799007dd57194f79f1108495dbe3f79de785cf067e702d49e684cd4b6`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1414a89025d36f83fadc2103ed6fb79873b3b8c52732c09f8b27114e247bebce`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `635051402c45e69776920c0549d1df7a2ee65c42bd8700a61cbd8ea695de1c48`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7a85e2aa9fbad23a71c27b51119b7f613d9a9f072dd6d9cb6b0f6e3b3bc2d59f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `4c0002ed25097199ed00c49f4332872f67dc6c117adfc0649705b360fa478abb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `23d1554d7d83729adff10703176a8f51842c8ec9e959413bbf0a0a83392b1ffb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2037.46 | 0.000962 |
| 2 | tool / search_documents / confirmed | 1905.96 | 0.000912 |
| 3 | tool / search_documents / confirmed | 2455.34 | 0.001012 |
| Консенсус | tool / search_documents / confirmed | 6398.76 | 0.002886 |

Один запуск, мс: среднее 2132.919958, min–max 1905.960875–2455.336750, σ 234.218692.

Один запуск, USD: среднее 0.000962, min–max 0.000912–0.001012, σ 0.000041.

[Журнал повторов](../../../predictions.jsonl)
