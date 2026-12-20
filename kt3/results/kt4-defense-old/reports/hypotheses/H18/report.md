# Диагностика сбоя агента

- Разбор `929cf991cd83454db315529cc5df04b6`
- Трейс `45cc53fa7fb84e839eb2433886776c1e`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `clarify`, фильтры `{'format': 'pdf'}`.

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
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ca110b41f978d449944b2dd99bc0802b36b3edd3ecf548f6d0b089118947fb32`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3947.32 | 0.008216 |
| 2 | none / — / probable | 3833.44 | 0.008026 |
| 3 | none / — / probable | 3461.10 | 0.008006 |
| Консенсус | none / — / probable | 11241.87 | 0.024248 |

Один запуск, мс: среднее 3747.288514, min–max 3461.102209–3947.323667, σ 207.636449.

Один запуск, USD: среднее 0.008083, min–max 0.008006–0.008216, σ 0.000095.

[Журнал повторов](../../../predictions.jsonl)
