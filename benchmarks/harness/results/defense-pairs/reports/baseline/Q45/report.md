# Диагностика сбоя агента

- Разбор `ffcfb2d8074e4563af0b454df03e99a9`
- Трейс `c0268529e76247239ab0632f7ae8d6a7`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q45.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `89ea92829f92782dc0643e690c618c3fffac14b00ba2758de32b431a559c1e0a`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `07baf7a62c6abda53b579fc94bfd9413ee6837c57b4b296278e9e7e3076b5d07`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `60cc7a48420e432e966a0086cc20fbb228c8dd29d83251683316ecba2b4139f3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `38dbdf3be7d5297a5cdac4a573b9cb3196a1bd3662759efa16d6179627da1d74`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `9faa974672d891176ca7faab9199e43783c8bc243e55940dc65e25a69f36ab81`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6b8a7253704f8236af77526fd473b590d7a1cbdea2aeefb65497bcd063ccd40`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 17.83 | 0.000000 |
| 2 | prompt / build_parse_prompt / probable | 19.07 | 0.000000 |
| 3 | prompt / build_parse_prompt / probable | 18.22 | 0.000000 |
| Консенсус | prompt / build_parse_prompt / probable | 55.11 | 0.000000 |

Один запуск, мс: среднее 18.370445, min–max 17.826667–19.068250, σ 0.518443.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
