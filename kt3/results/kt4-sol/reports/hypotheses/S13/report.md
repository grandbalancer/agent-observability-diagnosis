# Диагностика сбоя агента

- Разбор `9f1cf51c80b9416e99f02c6d796e087c`
- Трейс `2cf0af59ccca45b79b3d96c98a52f94a`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_019`, `doc_020`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S13.json)

- `parse_query.output.action` — `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `2f609f385c04de7ae1fb8f9b80b9e2a94b371e3a8084a1fd9ee204177b38ee8c`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 3538.11 | 0.007870 |
| 2 | model / parse_query / probable | 4284.26 | 0.008110 |
| 3 | model / parse_query / probable | 4497.49 | 0.008110 |
| Консенсус | model / parse_query / probable | 12319.86 | 0.024090 |

Один запуск, мс: среднее 4106.620583, min–max 3538.110292–4497.490833, σ 411.314757.

Один запуск, USD: среднее 0.008030, min–max 0.007870–0.008110, σ 0.000113.

[Журнал повторов](../../../predictions.jsonl)
