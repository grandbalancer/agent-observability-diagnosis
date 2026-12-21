# Диагностика сбоя агента

- Разбор `072a6f4f911b476dba24570a37891498`
- Трейс `d1e9af9b66114ff3a49ea1a1e6a2224d`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_057`.

Дополнительные шаги с ошибкой `compose_answer` (unchecked)

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q46.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a08809e71b50d60a1738a40a3eb51a89c4b4cb693cb45fef22d0f5266632f29f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `81fe971b203a7e5f0a43ec4affbbb5b221a29a4a9bd9840f8fb5930f618a2b39`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `691a51b834324d3f5174729d88c3da8835ffeb72ef8020a86a12cdeed8e84887`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `34aad1e1e16148fc47aecca46621e6365c30962ad1607a38a88a1a7772f0aab8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `363483e738ea39f842b78485e39c867c45a7fac222d1663f88efa1a4b34ea7f6`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c602a6b32349db6cbe5a3e21f3a2c2e85b87832348afec60f40b6210f2afdc99`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0755c05dc594680a6a2687eb4703fbfa31cfa2c03043cd01cf5a8e03a5efa018`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0d703de03c83c9a749084fd9e4775bd767596a44415811e3be5f1df6b04007c2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 5782.76 | 0.002976 |
| 2 | prompt / build_answer_prompt / probable | 4119.44 | 0.002076 |
| 3 | prompt / build_answer_prompt / probable | 4108.11 | 0.002066 |
| Консенсус | prompt / build_answer_prompt / probable | 14010.31 | 0.007118 |

Один запуск, мс: среднее 4670.104083, min–max 4108.106625–5782.764042, σ 786.783010.

Один запуск, USD: среднее 0.002373, min–max 0.002066–0.002976, σ 0.000427.

[Журнал повторов](../../../predictions.jsonl)
