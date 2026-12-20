# Диагностика сбоя агента

- Разбор `87cdf28f7b4943188204b4f8973103b9`
- Трейс `5880fe0581ac45359547065c4ce39c44`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V20.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `543a8080e1e58cbd463fd17f73491d128dc985657fdb40517a11390207c303a9`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `d503eedeb298f43bf52defe04cefa7fdbb72fb29b437e6ad94f1ab58a67b1122`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `e74c0b0b9bcc8d8756461636d7b632ffd85fa0a68f8c56f27a27800736112c02`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `91b090bf2099ee03f0a88b51dc925e89c8e492ad437b26a9edce401e511ba6f6`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a257cc488805ab0c9fa50b0e5f475795df92c2c6db6b2278494ade024d55da33`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `60cc7a48420e432e966a0086cc20fbb228c8dd29d83251683316ecba2b4139f3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `a80765f9bae1cf7ed95b11012dec7377fa78e1f6e9822cdb80610c37c9f04246`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 16.23 | 0.000000 |
| 2 | model / compose_answer / probable | 16.14 | 0.000000 |
| 3 | model / compose_answer / probable | 15.75 | 0.000000 |
| Консенсус | model / compose_answer / probable | 48.12 | 0.000000 |

Один запуск, мс: среднее 16.038958, min–max 15.746875–16.228959, σ 0.209630.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
