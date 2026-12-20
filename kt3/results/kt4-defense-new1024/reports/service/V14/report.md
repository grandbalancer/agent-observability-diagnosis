# Диагностика сбоя агента

- Разбор `1cd8fc25fe824c16b7146404d81704ca`
- Трейс `cd27ca4371be45fe96e49313af1a9482`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.052 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V14.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d32b4c3f3d62d5229000d900ee3b2cf1a280efe9e01d899c29ff2837f570f2c0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2cc8261730cf01752553ec559b71aff66ac710f3dcb642227b72c1e514b2ec9d`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `e5eba63bb137c7c77ef4f07fa3162a9658594221ba9ed20dd5eeac723926a2d2`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `863420411d91244041a8762a6a47544bd8176277029bc8a348fc02dde409d70d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2c375c7fdbdbc062acc12f981dbf8d9efc2412f8c5e38182dbe170d552cf2ba9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `584f9bd35526cc1f91c5c321a35363823c50c741a1c59dfb731ad8d9a12d7fc5`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `d9e4b30682cec0c0ed1bf870d546aa01400393a12ee9e1b79c61615c099af0ce`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1927.57 | 0.000854 |
| 2 | model / compose_answer / confirmed | 1783.28 | 0.000864 |
| 3 | model / compose_answer / confirmed | 1839.46 | 0.000924 |
| Консенсус | model / compose_answer / confirmed | 5550.31 | 0.002642 |

Один запуск, мс: среднее 1850.104875, min–max 1783.280459–1927.570042, σ 59.384567.

Один запуск, USD: среднее 0.000881, min–max 0.000854–0.000924, σ 0.000031.

[Журнал повторов](../../../predictions.jsonl)
