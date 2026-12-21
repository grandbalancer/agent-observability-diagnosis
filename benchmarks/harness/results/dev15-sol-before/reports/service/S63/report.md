# Диагностика сбоя агента

- Разбор `15b3c108bdc94667b4124b67daf1b115`
- Трейс `1f51209877c8494094603a702aa76689`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_063`; фильтры `{'filename': '063_03-qa-matrix.md'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтры разбора расходятся с принятым эталоном итога. `parse_query.input.schema`, `parse_query.output.filters` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.013 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 3/3 |

Эталон разбора по явным ограничениям запроса: `{'filename': '063_03-qa-matrix.md'}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `15b3c108bdc94667b4124b67daf1b115`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S63.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `6252998404799da9ec7f33b1a914875defd2562910cb7fc6dd404333df9242fc`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `d291721114213bd9b1b62efd005826152ed7a1ac35206ddd6232529ce53459cb`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7f15974f7c62110953538ea8e8eba91d9489dd6e99165353419ad849f418f2a1`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c185b8645def531c9c9c9315e6957058688b6639f72c86f80c3736c485cd5563`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `971b859ad55a008e47088a27e495bfb1f9d9a88eb823b00f68b4177859f8a230`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `054030e92762bcd95d98ede7db8d200461bfeb2db0e1b6adcfba2117c871a9cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 5084.70 | 0.008164 |
| 2 | model / parse_query / probable | 9448.66 | 0.008794 |
| 3 | model / parse_query / probable | 6336.96 | 0.008164 |
| Консенсус | model / parse_query / probable | 20870.32 | 0.025122 |

Один запуск, мс: среднее 6956.773514, min–max 5084.701583–9448.662792, σ 1834.696981.

Один запуск, USD: среднее 0.008374, min–max 0.008164–0.008794, σ 0.000297.

[Журнал повторов](../../../predictions.jsonl)
