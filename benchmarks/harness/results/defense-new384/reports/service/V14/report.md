# Диагностика сбоя агента

- Разбор `60bad4669f6c4935b5f7751b2cd943d8`
- Трейс `20c8394303734e80a3038bd06bac6f72`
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

Попыток 6 из 12, 0.065 с, 0.00000 USD.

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
| 1 | model / compose_answer / confirmed | 2222.89 | 0.000854 |
| 2 | model / compose_answer / confirmed | 2288.20 | 0.000874 |
| 3 | model / compose_answer / confirmed | 2132.43 | 0.000864 |
| Консенсус | model / compose_answer / confirmed | 6643.52 | 0.002592 |

Один запуск, мс: среднее 2214.507250, min–max 2132.433416–2288.199292, σ 63.866751.

Один запуск, USD: среднее 0.000864, min–max 0.000854–0.000874, σ 0.000008.

[Журнал повторов](../../../predictions.jsonl)
