# Диагностика сбоя агента

- Разбор `82e1b4d9dffd49159a09a62ef2c36516`
- Трейс `89714ec5fb9440e3bad64636ab581abd`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_019`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S44.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9faf5cffed09db72bb22b43646e77b385dcf503d5fbb2ebbfdf27d1cbebd078e`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `906c8da77ff8eeabcddff492d8ccbb38512f250cce271e0aecf1fabdb1c046a3`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `8bb8bde7f035e03f27210ba4e610a816fdd8195cdee06bbb1bf0ae562b6feca0`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1642.74 | 0.000590 |
| 2 | prompt / build_parse_prompt / probable | 1175.00 | 0.000590 |
| 3 | prompt / build_parse_prompt / probable | 1092.50 | 0.000590 |
| Консенсус | prompt / build_parse_prompt / probable | 3910.24 | 0.001770 |

Один запуск, мс: среднее 1303.413708, min–max 1092.501083–1642.741875, σ 242.293411.

Один запуск, USD: среднее 0.000590, min–max 0.000590–0.000590, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
