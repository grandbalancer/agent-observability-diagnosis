# Диагностика сбоя агента

- Разбор `4a8d434cf3324783bb954ed715c28e4d`
- Трейс `30d21f3ecd0f4919bb6368ce3860176c`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_055`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. Инструмент повторил вызов после ошибки аргументов. База получила другие аргументы, чем поисковый инструмент. `search_documents.level`, `search_documents.status_message`, `search_documents[1].status_message`, `search_documents[2].input`, `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H15.json)

- `search_documents.level` — `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` — `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents[1].status_message` — `/trace/spans/search_documents/metadata/attempts/0/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents[2].input` — ссылка не разрешилась.
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `235a0aa98a1cc71f6383b16f29c2b86c59015c0f77c86dd374ea1d55fa2cd67a`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `1509c81d62db849af1eb0b06d5a66d1423927ba05395915ca500d868b36f4ea7`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2d18d9793ee5a49dfd670ffb88e8b1b664d061dc045d8fbb12e0fa223768788b`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `92948011f5e4bf6805984ca93a3998f1023131d8d2ab71334ce77f87326fdfd3`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `0fb92905f67dd5bd1423550831b662b04c2554f9fee3066564c891329b0152e4`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1492.30 | 0.000600 |
| 2 | tool / search_documents / probable | 1423.38 | 0.000600 |
| 3 | tool / search_documents / probable | 1579.21 | 0.000600 |
| Консенсус | tool / search_documents / probable | 4494.89 | 0.001800 |

Один запуск, мс: среднее 1498.296653, min–max 1423.377542–1579.210750, σ 63.759716.

Один запуск, USD: среднее 0.000600, min–max 0.000600–0.000600, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
