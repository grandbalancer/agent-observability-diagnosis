# Диагностика сбоя агента

- Разбор `918476b0fb8044fda0256c4a59e9a26e`
- Трейс `e9fc4b246dc74aa7820f9d27e99fc3b4`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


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
| 1 | tool / search_documents / probable | 1902.70 | 0.000892 |
| 2 | tool / search_documents / probable | 1907.69 | 0.000912 |
| 3 | tool / search_documents / probable | 1888.56 | 0.000742 |
| Консенсус | tool / search_documents / probable | 5698.95 | 0.002546 |

Один запуск, мс: среднее 1899.650472, min–max 1888.562250–1907.691375, σ 8.101254.

Один запуск, USD: среднее 0.000849, min–max 0.000742–0.000912, σ 0.000076.

[Журнал повторов](../../../predictions.jsonl)
