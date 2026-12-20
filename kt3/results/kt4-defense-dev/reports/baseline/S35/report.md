# Диагностика сбоя агента

- Разбор `32224f94e40240af975680771e3d1faf`
- Трейс `9125217549224dda923e4e9e8e15f263`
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

[Сохранённые значения](../../../traces/S35.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0c1a7a2c718a31078e0761485cb68a9ec6ee31d053b90505aa5a785115b262a9`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `7edf7b2af7c7a1be21ced9127f431d09b6c8e3fa54d40a3c68e89a73b66c28bf`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2bc84be52aab5437df56b3825a8a70621388ab3574ff82a82e979a3970fdd5b3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.56 | 0.000000 |
| 2 | — / — / unresolved | 1.06 | 0.000000 |
| 3 | — / — / unresolved | 1.06 | 0.000000 |
| Консенсус | — / — / unresolved | 3.68 | 0.000000 |

Один запуск, мс: среднее 1.225375, min–max 1.057125–1.560833, σ 0.237205.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
