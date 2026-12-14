# Диагностика сбоя агента

- Разбор `07eef6793ed347c7a63679f96562b206`
- Трейс `87864cb3e25e4bfbb948d807dec092de`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_008`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `07eef6793ed347c7a63679f96562b206`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S08.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8afc1e6269139b2749a344cd9dc0508653317ad1643023207553a18585d38b47`)
- `session.context` — `/trace/session/context` (SHA-256 `aa864bb0d67e76b55e2bf2e275673ed267a2c0e14d6a4f15cd3f8738aaa20ee9`)
- `build_parse_prompt.output.context` — `/trace/spans/build_parse_prompt/output/context` (SHA-256 `e764ef17c505c672cfc40654d2d5ba13e60d1619159bc3cb30741a13aea091c4`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `cf8d4246626c812fb0da15d5dfd56ae5cda2652bcfa056ce235486e528c21ae2`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `373fe1eb70b323db85e0d492dea1e4f5ab4083d3bb73e8bc6a9c0458c143c9c1`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `155c7e12dbd284f13f0dcfc48bb35a110cf6acc66f8f13286c900c9e100abc84`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d0805d6d7a0962a7bc84806ed296071161b07a526db73b25474e9bd28bfd5473`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `9adab39937f2411fed0e4283aee6b56e4f5b9e1c96ec1c1c039d9f78abad593e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1357.27 | 0.000612 |
| 2 | prompt / build_parse_prompt / confirmed | 1645.68 | 0.000612 |
| 3 | prompt / build_parse_prompt / confirmed | 1282.31 | 0.000612 |
| Консенсус | prompt / build_parse_prompt / confirmed | 4285.26 | 0.001836 |

Один запуск, мс: среднее 1428.418708, min–max 1282.308625–1645.679958, σ 156.645136.

Один запуск, USD: среднее 0.000612, min–max 0.000612–0.000612, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
