# Диагностика сбоя агента

- Разбор `5339726ea32e4801a8b4b7c944a9cee2`
- Трейс `c17fb6abb2874bcaa0b0c774e56310d7`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_057`.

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

[Сохранённые значения](../../../traces/Q19.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a08809e71b50d60a1738a40a3eb51a89c4b4cb693cb45fef22d0f5266632f29f`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c602a6b32349db6cbe5a3e21f3a2c2e85b87832348afec60f40b6210f2afdc99`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0755c05dc594680a6a2687eb4703fbfa31cfa2c03043cd01cf5a8e03a5efa018`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0d703de03c83c9a749084fd9e4775bd767596a44415811e3be5f1df6b04007c2`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `691a51b834324d3f5174729d88c3da8835ffeb72ef8020a86a12cdeed8e84887`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `6da8850b5c96cc303a7e759e91d50a8476fe9d4ef8caff65037567757f3bd1b9`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `608b41da46e39a055bdb7eb9b2b5cd62b2aef5744a6d238fc3130de70b99baea`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3007.04 | 0.007972 |
| 2 | none / — / probable | 2959.31 | 0.008022 |
| 3 | none / — / probable | 3098.86 | 0.008082 |
| Консенсус | none / — / probable | 9065.21 | 0.024076 |

Один запуск, мс: среднее 3021.736028, min–max 2959.306541–3098.859292, σ 57.911846.

Один запуск, USD: среднее 0.008025, min–max 0.007972–0.008082, σ 0.000045.

[Журнал повторов](../../../predictions.jsonl)
