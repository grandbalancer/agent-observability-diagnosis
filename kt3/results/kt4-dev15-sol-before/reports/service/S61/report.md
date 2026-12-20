# Диагностика сбоя агента

- Разбор `737e8f580eaa419da76bb0a62bf5c0dc`
- Трейс `dc45fe13015545b39fa0b22d0cec17d0`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_002`; фильтры `{'filename': 'colloquium_diffusion_lecture1.pdf'}`.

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

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.008 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 3/3 |

Эталон разбора по явным ограничениям запроса: `{'filename': 'colloquium_diffusion_lecture1.pdf'}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `737e8f580eaa419da76bb0a62bf5c0dc`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S61.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `f02d1af1be18413c0a1ae7f7c716837e7ca794323eca637ab176b93e4cf332e3`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1f98d76e832d3a49d7e5e53b1d2718ed10d6a34dd1d8840ec48f996a62732125`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c4810aefef73947b7899b489d38ccdfb7b882070e8b159d443303a56448c801c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `24664251c374c67bea600f6bd5878cbdccd363c85e12af3566f2928b5e3cac5e`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `36c66374deb8c08f2b88416bcf1c8ab86868d4d8c0de1fa9e64ef44119c4b015`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 4595.75 | 0.008178 |
| 2 | model / parse_query / probable | 4675.10 | 0.008178 |
| 3 | model / parse_query / probable | 4537.97 | 0.007938 |
| Консенсус | model / parse_query / probable | 13808.82 | 0.024294 |

Один запуск, мс: среднее 4602.940709, min–max 4537.969209–4675.104042, σ 56.215552.

Один запуск, USD: среднее 0.008098, min–max 0.007938–0.008178, σ 0.000113.

[Журнал повторов](../../../predictions.jsonl)
