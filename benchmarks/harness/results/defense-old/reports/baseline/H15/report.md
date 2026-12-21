# Диагностика сбоя агента

- Разбор `3dbf4b6a224d4431b1be839582ddba27`
- Трейс `a51f59329224432ab1a1fe6386f99489`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_055`.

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

[Сохранённые значения](../../../traces/H15.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2d18d9793ee5a49dfd670ffb88e8b1b664d061dc045d8fbb12e0fa223768788b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `92948011f5e4bf6805984ca93a3998f1023131d8d2ab71334ce77f87326fdfd3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0fb92905f67dd5bd1423550831b662b04c2554f9fee3066564c891329b0152e4`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 2.81 | 0.000000 |
| 2 | tool / search_documents / probable | 2.30 | 0.000000 |
| 3 | tool / search_documents / probable | 2.31 | 0.000000 |
| Консенсус | tool / search_documents / probable | 7.41 | 0.000000 |

Один запуск, мс: среднее 2.470555, min–max 2.295916–2.810333, σ 0.240291.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
