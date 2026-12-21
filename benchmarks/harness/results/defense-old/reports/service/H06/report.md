# Диагностика сбоя агента

- Разбор `349fbe01ad7c4389a6a762231610792f`
- Трейс `3d81a1e6cc8244ea969535816cd62b18`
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

[Сохранённые значения](../../../traces/H06.json)

- `build_parse_prompt.metadata.prompt_version` из `/trace/spans/build_parse_prompt/metadata/prompt_version` (SHA-256 `606bee3a218cb2c6a8c3f448aaa2522d5db2bbbb8587ef325d2dbf1f4bf9d703`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `08ca6a0340a9e090a05712f4e8e9ba42f684e2fe0263e71f9b3532daaf01393f`)
- `git:prompts/parse.md` из `/code_reference/parse_template` (SHA-256 `aa0b3540893fb04ab629cecefba7ca7e5d5870b6ccb085d9f7a502c7ffd7b564`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9e986f2b727255a1d8355fb7528d00e298118cb12ed1c65e33887ea79fa3168a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `c3881d0b7245d91baf168f37fb74a5fd1f4971d15dfa9a5251438e8c32e67bbf`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cd1b0c69655aab57b2661cd6384f8e8cbadbf4efc752fee5fafd4df5db4806ad`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `85696f433ee5779983baea30c3f9c6e3dc7525e280f1fde5dd94a8555ceadd8b`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `93f4a68b091d8234844189d92e3a7c44c337322fccc7b4c801415ead5ba8c93d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2352.91 | 0.001062 |
| 2 | prompt / build_parse_prompt / probable | 1998.65 | 0.000952 |
| 3 | prompt / build_parse_prompt / probable | 1840.51 | 0.000942 |
| Консенсус | prompt / build_parse_prompt / probable | 6192.07 | 0.002956 |

Один запуск, мс: среднее 2064.023444, min–max 1840.509541–2352.912375, σ 214.234430.

Один запуск, USD: среднее 0.000985, min–max 0.000942–0.001062, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
