# Диагностика сбоя агента

- Разбор `b2cf1c43a2f944dc92ba7567d069e41a`
- Трейс `48629857d6434d3190f480186221f972`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_019`, `doc_020`.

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

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S13.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2f609f385c04de7ae1fb8f9b80b9e2a94b371e3a8084a1fd9ee204177b38ee8c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4869.40 | 0.008648 |
| 2 | model / parse_query / probable | 5427.86 | 0.008928 |
| 3 | model / parse_query / probable | 6833.59 | 0.008808 |
| Консенсус | model / parse_query / probable | 17130.86 | 0.026384 |

Один запуск, мс: среднее 5710.285834, min–max 4869.403209–6833.589292, σ 826.368718.

Один запуск, USD: среднее 0.008795, min–max 0.008648–0.008928, σ 0.000115.

[Журнал повторов](../../../predictions.jsonl)
