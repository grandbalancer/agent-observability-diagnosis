# Диагностика сбоя агента

- Разбор `5c8e61f2ef6947c2a8350f274cfc4785`
- Трейс `d3b116f774e946bc93ff8c48b04e70ac`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_001`.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | не выполнялся | — |
| `search_documents` | не выполнялся | — |
| `build_answer_prompt` | не выполнялся | — |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S06.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8eab8037ebb52c225dec926f5c0c79be655edffa31dde5ebe40c03bac1472330`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` — `/trace/session/context` (SHA-256 `e2b14f3bca4d11606157917a83e8208b141865d696d5c7a714a82bbf70cc43bb`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1.03 | 0.000000 |
| 2 | prompt / build_parse_prompt / probable | 0.90 | 0.000000 |
| 3 | prompt / build_parse_prompt / probable | 0.89 | 0.000000 |
| Консенсус | prompt / build_parse_prompt / probable | 2.82 | 0.000000 |

Один запуск, мс: среднее 0.941014, min–max 0.887958–1.030625, σ 0.063722.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
