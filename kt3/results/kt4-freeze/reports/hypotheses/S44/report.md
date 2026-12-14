# Диагностика сбоя агента

- Разбор `74a0ef2aea1a4537819cd48b5e8956ea`
- Трейс `866fe468b93b4c478a7d59520bab611a`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_019`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S44.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `9faf5cffed09db72bb22b43646e77b385dcf503d5fbb2ebbfdf27d1cbebd078e`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` — `/trace/session/context` (SHA-256 `906c8da77ff8eeabcddff492d8ccbb38512f250cce271e0aecf1fabdb1c046a3`)
- `build_parse_prompt.output.context` — `/trace/spans/build_parse_prompt/output/context` (SHA-256 `8bb8bde7f035e03f27210ba4e610a816fdd8195cdee06bbb1bf0ae562b6feca0`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1433.56 | 0.000620 |
| 2 | prompt / build_parse_prompt / probable | 1498.99 | 0.000620 |
| 3 | prompt / build_parse_prompt / probable | 1388.73 | 0.000620 |
| Консенсус | prompt / build_parse_prompt / probable | 4321.29 | 0.001860 |

Один запуск, мс: среднее 1440.428917, min–max 1388.732583–1498.992375, σ 45.274522.

Один запуск, USD: среднее 0.000620, min–max 0.000620–0.000620, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
