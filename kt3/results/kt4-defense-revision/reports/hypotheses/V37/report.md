# Диагностика сбоя агента

- Разбор `c9e8c27714834038a2dc04c97bc99313`
- Трейс `3383dd84c48249f8a19147d434a3eb51`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `clarify`.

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

[Сохранённые значения](../../../traces/V37.json)

- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5dabb05f9261b5d73f42c01f5517c4e27bd766ac030c7dca86deba38abeef79a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4260.23 | 0.008376 |
| 2 | model / parse_query / probable | 7903.24 | 0.010284 |
| 3 | none / — / probable | 5852.09 | 0.009096 |
| Консенсус | none / — / probable | 18015.56 | 0.027756 |

Один запуск, мс: среднее 6005.187292, min–max 4260.234084–7903.242500, σ 1491.186943.

Один запуск, USD: среднее 0.009252, min–max 0.008376–0.010284, σ 0.000787.

[Журнал повторов](../../../predictions.jsonl)
