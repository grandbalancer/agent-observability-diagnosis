# Диагностика сбоя агента

- Разбор `5eff495ef3614346ba86bfe130358516`
- Трейс `d7757f3765fb4ebd9d85fca37d592cca`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_038`; фильтры `{'format': 'md'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.018 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `5eff495ef3614346ba86bfe130358516`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H05.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `6cd51255b235bc2ede2ea79adaf0d1f68e4f2bea371fb76dd117a5279ab9ab09`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `f62b68a5d541ea8a6fea33fce1b60de7795efb4d2ad3453c6dcfbd6c47b5a347`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `c6cad4cfe177ed62bde210c3e3966884b8f3afcf3ffd26fe985f003f0ca20837`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f65f01f692f87fb682899c8d2b85cfc4412da32afbddc8d7b388d8baee4bf7a1`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `b58ebf8b2990889474e66ab4fd1ae9b57bf7655dd2e0dc9f0ef23b99d1a782ba`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `54ef40eedce3fb37de7712ba28c57ecdb546c83b225996d05f134e634591be94`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a522c2d9a370bcf331cd124584503970edf90bc1cf6a101d3472aecc8ea2b600`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f3ae5a21c81db7ac3a10f92832a73f385dea48d2b13d6aa998c7454ae6f8bbcf`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1648.28 | 0.000606 |
| 2 | prompt / build_answer_prompt / confirmed | 2153.55 | 0.000606 |
| 3 | prompt / build_answer_prompt / confirmed | 1872.72 | 0.000606 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5674.56 | 0.001818 |

Один запуск, мс: среднее 1891.519569, min–max 1648.281625–2153.554125, σ 206.704393.

Один запуск, USD: среднее 0.000606, min–max 0.000606–0.000606, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
