# Диагностика сбоя агента

- Разбор `496bcf8555914e7cb8b3d559dc1ed4c8`
- Трейс `2cf0af59ccca45b79b3d96c98a52f94a`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_020`, `doc_019`.

Отклонено при проверке по источнику — `filters.doc_type`.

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

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.003 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Эталон разбора по явным ограничениям запроса: `{}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `496bcf8555914e7cb8b3d559dc1ed4c8`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S13.json)

- `parse_query.output.action` — `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `80f3b65f298afac2a0885ba2586acbd861440262b9e84b1f7a9794b7091ef31a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `2f609f385c04de7ae1fb8f9b80b9e2a94b371e3a8084a1fd9ee204177b38ee8c`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4128.68 | 0.008120 |
| 2 | model / parse_query / probable | 3717.97 | 0.007870 |
| 3 | model / parse_query / probable | 4020.10 | 0.007870 |
| Консенсус | model / parse_query / probable | 11866.75 | 0.023860 |

Один запуск, мс: среднее 3955.582680, min–max 3717.973541–4128.678083, σ 173.764346.

Один запуск, USD: среднее 0.007953, min–max 0.007870–0.008120, σ 0.000118.

[Журнал повторов](../../../predictions.jsonl)
