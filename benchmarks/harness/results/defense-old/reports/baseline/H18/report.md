# Диагностика сбоя агента

- Разбор `577d511d5cea4a5ba3d6727cc3b0c25d`
- Трейс `45cc53fa7fb84e839eb2433886776c1e`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/H18.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1f2dc381c417adeb29feb52edac6cd6f17406dfd86957f54e2ccfb4838d5b94d`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ca110b41f978d449944b2dd99bc0802b36b3edd3ecf548f6d0b089118947fb32`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.81 | 0.000000 |
| 2 | — / — / unresolved | 1.10 | 0.000000 |
| 3 | — / — / unresolved | 0.73 | 0.000000 |
| Консенсус | — / — / unresolved | 2.63 | 0.000000 |

Один запуск, мс: среднее 0.877486, min–max 0.726083–1.095250, σ 0.157848.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
