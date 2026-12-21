# Диагностика сбоя агента

- Разбор `d9b206ca2c47471f8f3a4c8d85073039`
- Трейс `48629857d6434d3190f480186221f972`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S13.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2f609f385c04de7ae1fb8f9b80b9e2a94b371e3a8084a1fd9ee204177b38ee8c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.31 | 0.000000 |
| 2 | — / — / unresolved | 1.01 | 0.000000 |
| 3 | — / — / unresolved | 1.02 | 0.000000 |
| Консенсус | — / — / unresolved | 3.34 | 0.000000 |

Один запуск, мс: среднее 1.112319, min–max 1.007250–1.311625, σ 0.141000.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
