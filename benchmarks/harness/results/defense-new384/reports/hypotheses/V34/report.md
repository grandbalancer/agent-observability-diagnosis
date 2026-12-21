# Диагностика сбоя агента

- Разбор `5a8c07cf761a4879a3d9c7c97f58a4b5`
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
| `search_documents` | fail | Инструмент вернул ошибку. База получила другие аргументы, чем поисковый инструмент. `search_documents.level`, `search_documents.status_message`, `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V34.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `c085cd8c1bda9a7daff279e5414428e34f524e9a4ed529c8bd23aabcc9ff9b2e`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `f3df7fa264f4d288f9062ddad7be9d2b5c792b064b4002386e2d123dc15465a2`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `3721546cfbebd731cfbd9d835d48b66ae358665ecd39bdb5b56114803bd93137`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8274f70ca2d845aa0c5f946d0c68060a9f4d15a86991610bac65547529c8c961`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d9a8419829186647a1fd5f6fa0858ec6092fafae6c5a8c7381f50ae0bb2b4ccf`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1950.99 | 0.000874 |
| 2 | tool / search_documents / probable | 1491.87 | 0.000724 |
| 3 | tool / search_documents / probable | 1477.82 | 0.000794 |
| Консенсус | tool / search_documents / probable | 4920.67 | 0.002392 |

Один запуск, мс: среднее 1640.224319, min–max 1477.821625–1950.985125, σ 219.815864.

Один запуск, USD: среднее 0.000797, min–max 0.000724–0.000874, σ 0.000061.

[Журнал повторов](../../../predictions.jsonl)
