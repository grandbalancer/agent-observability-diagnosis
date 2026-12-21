# Диагностика сбоя агента

- Разбор `2ccdee5355c04b46bad563aa2fd41a05`
- Трейс `d1e9af9b66114ff3a49ea1a1e6a2224d`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_057`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q46.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a08809e71b50d60a1738a40a3eb51a89c4b4cb693cb45fef22d0f5266632f29f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c602a6b32349db6cbe5a3e21f3a2c2e85b87832348afec60f40b6210f2afdc99`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0755c05dc594680a6a2687eb4703fbfa31cfa2c03043cd01cf5a8e03a5efa018`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0d703de03c83c9a749084fd9e4775bd767596a44415811e3be5f1df6b04007c2`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `691a51b834324d3f5174729d88c3da8835ffeb72ef8020a86a12cdeed8e84887`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `81fe971b203a7e5f0a43ec4affbbb5b221a29a4a9bd9840f8fb5930f618a2b39`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.96 | 0.000000 |
| 2 | — / — / unresolved | 3.22 | 0.000000 |
| 3 | — / — / unresolved | 3.34 | 0.000000 |
| Консенсус | — / — / unresolved | 10.52 | 0.000000 |

Один запуск, мс: среднее 3.507944, min–max 3.223250–3.961875, σ 0.324420.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
