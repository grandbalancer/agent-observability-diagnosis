# Диагностика сбоя агента

- Разбор `cc945a19dfa24b76b052b2f5976904d5`
- Трейс `039ef2b8400a449caba7e1d05dea7e85`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_059`.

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

[Сохранённые значения](../../../traces/Q35.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4d13e2e9fa82f31591f1703436b9f601663a123d5892440dda5d93ff7e341c41`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `24ea7d0c510aa96efe7a65c66e198d8b60ff63cf76a7c7174f452541c9c8a3c1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `60f02070cfb0e357372c4c75ff3cf17e863164ae76780bc6e1298000d4a9d39e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `404c266c2b722b84380542c3d17288eeca7dc042c5e1a514f05a18caaf029c65`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `0acb676fa431fed6e7aa8cabbd757c8844c2d8735191ff578be9ca7c73b6bd93`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `8de5220f23abe530b82f6b24de8903abbfa0f5907e817be153ebfd742e335652`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `fe0e3ecb4544267af98125e0c74ffe810b86bef73bbad85b48ab19011b925044`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 9.12 | 0.000000 |
| 2 | none / — / probable | 8.71 | 0.000000 |
| 3 | none / — / probable | 8.67 | 0.000000 |
| Консенсус | none / — / probable | 26.49 | 0.000000 |

Один запуск, мс: среднее 8.831639, min–max 8.665333–9.121041, σ 0.205397.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
