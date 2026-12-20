# Диагностика сбоя агента

- Разбор `cbb1bf75767b42f095dbf8db3c35cfbe`
- Трейс `51d2bbf27a054ad0aca86dc5bfc1d5f0`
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
| 1 | none / — / probable | 4396.13 | 0.008370 |
| 2 | none / — / probable | 5780.07 | 0.009100 |
| 3 | none / — / probable | 4544.79 | 0.008430 |
| Консенсус | none / — / probable | 14720.98 | 0.025900 |

Один запуск, мс: среднее 4906.994681, min–max 4396.126917–5780.065958, σ 620.330748.

Один запуск, USD: среднее 0.008633, min–max 0.008370–0.009100, σ 0.000331.

[Журнал повторов](../../../predictions.jsonl)
