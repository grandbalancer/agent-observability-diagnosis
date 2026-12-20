# Диагностика сбоя агента

- Разбор `7b5c95a97c32476abac2b1a49de5fbd2`
- Трейс `830588175a354b7c9af640220651e71c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_008`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S08.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `8afc1e6269139b2749a344cd9dc0508653317ad1643023207553a18585d38b47`)
- `session.context` из `/trace/session/context` (SHA-256 `aa864bb0d67e76b55e2bf2e275673ed267a2c0e14d6a4f15cd3f8738aaa20ee9`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `e764ef17c505c672cfc40654d2d5ba13e60d1619159bc3cb30741a13aea091c4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `cf8d4246626c812fb0da15d5dfd56ae5cda2652bcfa056ce235486e528c21ae2`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `373fe1eb70b323db85e0d492dea1e4f5ab4083d3bb73e8bc6a9c0458c143c9c1`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `155c7e12dbd284f13f0dcfc48bb35a110cf6acc66f8f13286c900c9e100abc84`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d0805d6d7a0962a7bc84806ed296071161b07a526db73b25474e9bd28bfd5473`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9adab39937f2411fed0e4283aee6b56e4f5b9e1c96ec1c1c039d9f78abad593e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1310.99 | 0.000582 |
| 2 | prompt / build_parse_prompt / confirmed | 1258.94 | 0.000582 |
| 3 | prompt / build_parse_prompt / confirmed | 1194.20 | 0.000582 |
| Консенсус | prompt / build_parse_prompt / confirmed | 3764.14 | 0.001746 |

Один запуск, мс: среднее 1254.712597, min–max 1194.201875–1310.995000, σ 47.774244.

Один запуск, USD: среднее 0.000582, min–max 0.000582–0.000582, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
