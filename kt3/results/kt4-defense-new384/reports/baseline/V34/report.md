# Диагностика сбоя агента

- Разбор `b45183c5ad8f45cf9d863141d544e7ee`
- Трейс `789044db0da04da7ae5aa8c4ac264f46`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. `search_documents.level`, `search_documents.status_message` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V34.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `3721546cfbebd731cfbd9d835d48b66ae358665ecd39bdb5b56114803bd93137`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8274f70ca2d845aa0c5f946d0c68060a9f4d15a86991610bac65547529c8c961`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d9a8419829186647a1fd5f6fa0858ec6092fafae6c5a8c7381f50ae0bb2b4ccf`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 10.63 | 0.000000 |
| 2 | tool / search_documents / probable | 10.25 | 0.000000 |
| 3 | tool / search_documents / probable | 10.03 | 0.000000 |
| Консенсус | tool / search_documents / probable | 30.90 | 0.000000 |

Один запуск, мс: среднее 10.301264, min–max 10.029459–10.627416, σ 0.247121.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
