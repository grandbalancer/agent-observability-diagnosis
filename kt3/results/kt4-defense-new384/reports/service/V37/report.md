# Диагностика сбоя агента

- Разбор `77d8177191cb44f7b15c8fec116cd80c`
- Трейс `aed08c4599524dacb5a47c90f7d09ca4`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_016`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.028 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V37.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5dabb05f9261b5d73f42c01f5517c4e27bd766ac030c7dca86deba38abeef79a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 5889.51 | 0.008930 |
| 2 | none / — / probable | 4650.61 | 0.008470 |
| 3 | model / parse_query / probable | 6081.81 | 0.009040 |
| Консенсус | model / parse_query / probable | 16621.94 | 0.026440 |

Один запуск, мс: среднее 5540.645250, min–max 4650.608708–6081.815000, σ 634.228608.

Один запуск, USD: среднее 0.008813, min–max 0.008470–0.009040, σ 0.000247.

[Журнал повторов](../../../predictions.jsonl)
