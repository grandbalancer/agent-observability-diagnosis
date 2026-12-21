# Диагностика сбоя агента

- Разбор `dc0f461b7a0e46bc8a21d769874872c7`
- Трейс `a51f59329224432ab1a1fe6386f99489`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_055`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. База получила другие аргументы, чем поисковый инструмент. `search_documents.level`, `search_documents.status_message`, `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.014 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H15.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `235a0aa98a1cc71f6383b16f29c2b86c59015c0f77c86dd374ea1d55fa2cd67a`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `1509c81d62db849af1eb0b06d5a66d1423927ba05395915ca500d868b36f4ea7`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2d18d9793ee5a49dfd670ffb88e8b1b664d061dc045d8fbb12e0fa223768788b`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `92948011f5e4bf6805984ca93a3998f1023131d8d2ab71334ce77f87326fdfd3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0fb92905f67dd5bd1423550831b662b04c2554f9fee3066564c891329b0152e4`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1871.88 | 0.000900 |
| 2 | tool / search_documents / confirmed | 1931.58 | 0.000900 |
| 3 | tool / search_documents / confirmed | 1737.02 | 0.000840 |
| Консенсус | tool / search_documents / confirmed | 5540.47 | 0.002640 |

Один запуск, мс: среднее 1846.823319, min–max 1737.016083–1931.575916, σ 81.380519.

Один запуск, USD: среднее 0.000880, min–max 0.000840–0.000900, σ 0.000028.

[Журнал повторов](../../../predictions.jsonl)
