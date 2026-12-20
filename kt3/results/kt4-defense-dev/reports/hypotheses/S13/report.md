# Диагностика сбоя агента

- Разбор `6b8f2f71077a427787bbd9ff8c50a1e9`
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

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S13.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `2f609f385c04de7ae1fb8f9b80b9e2a94b371e3a8084a1fd9ee204177b38ee8c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 3660.34 | 0.008088 |
| 2 | model / parse_query / probable | 3151.65 | 0.007718 |
| 3 | model / parse_query / probable | 3953.95 | 0.008268 |
| Консенсус | model / parse_query / probable | 10765.94 | 0.024074 |

Один запуск, мс: среднее 3588.645750, min–max 3151.651667–3953.950458, σ 331.436633.

Один запуск, USD: среднее 0.008025, min–max 0.007718–0.008268, σ 0.000229.

[Журнал повторов](../../../predictions.jsonl)
