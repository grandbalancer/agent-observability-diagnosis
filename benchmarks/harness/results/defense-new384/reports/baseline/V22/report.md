# Диагностика сбоя агента

- Разбор `e93aec8c12754aea8750e6dd8aa44bbc`
- Трейс `dd1bb8fa53184c979e56dc27e3091e48`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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

[Сохранённые значения](../../../traces/V22.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `9bf25496385fee5b14d91b24908e1bff64f8630512e4eecf06c4d13712ce4e50`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ec2a8dd0c9b8d6f807777ac4e89ad2ad72b06b2f1bcbaed5c9f2a4b555f467`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6f60402909e7e9e7d7585a7c3f52a2bbced2afcca2d09a1e79978be039f90e5c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a672e45eb4ae5a99d67a3e2f09aebd83505113ae79c8436934c7b81abb35790e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `636ebcfa57c9898a407120c71e302d306571dfe4a2bc72bb28f348e414f824d1`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `614855d5f2cbad7eb444489192f7ea4ed179e4368355e679e8cb7ff2b679c8c8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `593e12bc22a43ed13a9b17543d401734517f5bf3b205b1db724186350fff0bb6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.97 | 0.000000 |
| 2 | — / — / unresolved | 3.83 | 0.000000 |
| 3 | — / — / unresolved | 3.87 | 0.000000 |
| Консенсус | — / — / unresolved | 12.67 | 0.000000 |

Один запуск, мс: среднее 4.222736, min–max 3.829875–4.965375, σ 0.525420.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
