# Диагностика сбоя агента

- Разбор `04c412751f4946c4bc043c255fcdbfba`
- Трейс `b257693f93f9499a9767b6d6d05c639b`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Версия или текст шаблона расходится с закреплённым шаблоном. `build_parse_prompt.metadata.prompt_version`, `build_parse_prompt.output`, `git:prompts/parse.md` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.012 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V10.json)

- `build_parse_prompt.metadata.prompt_version` из `/trace/spans/build_parse_prompt/metadata/prompt_version` (SHA-256 `606bee3a218cb2c6a8c3f448aaa2522d5db2bbbb8587ef325d2dbf1f4bf9d703`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `4db0ecec3535ae95219d6a602422f37b5c90dce092cc7e0197f1609f202c05d4`)
- `git:prompts/parse.md` из `/code_reference/parse_template` (SHA-256 `aa0b3540893fb04ab629cecefba7ca7e5d5870b6ccb085d9f7a502c7ffd7b564`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `cede81bbdb08b343ef6e1608bcf1da27734f834d9d19185c04e88e28566ad93c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `9f755cef17236af09864618962408dadbae19aadbce14410cd1bb1b329d60fb7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `ffb611aee266db0054a3aa63f0fe31cd24327460a0e0ea5af176306b441b3f0b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b476914ea50e2c9de992c5dc337960eb8dfeaf8aaeae9e68e4d6ffbc381aadfa`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0e185067462c0be32190d8cef9f9abad156b3493eb5b345333ca29a4f18ae235`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2167.38 | 0.000962 |
| 2 | prompt / build_parse_prompt / probable | 2305.33 | 0.000942 |
| 3 | prompt / build_parse_prompt / probable | 1956.95 | 0.000762 |
| Консенсус | prompt / build_parse_prompt / probable | 6429.66 | 0.002666 |

Один запуск, мс: среднее 2143.218334, min–max 1956.950542–2305.326292, σ 143.246149.

Один запуск, USD: среднее 0.000889, min–max 0.000762–0.000962, σ 0.000090.

[Журнал повторов](../../../predictions.jsonl)
