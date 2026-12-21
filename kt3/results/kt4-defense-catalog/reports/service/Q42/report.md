# Диагностика сбоя агента

- Разбор `6f77c026e14043e08d958326134e05fb`
- Трейс `4e37216e1a9c4cbda686149a82e7518c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Инструмент вернул ошибку. База получила другие аргументы, чем поисковый инструмент. `search_documents.level`, `search_documents.status_message`, `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.021 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q42.json)

- `search_documents.level` из `/trace/spans/search_documents/level` (SHA-256 `f717e7d817dbc0e03438173773012fc4130215c3d24c7c36c7cff8a9936b8301`)
- `search_documents.status_message` из `/trace/spans/search_documents/status_message` (SHA-256 `307072eb16f012e29a2410ca53c983235c1b84920fa09e294e2fff161c977eec`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `bfe681394b2f87b327c120b15a671035e803ea44dd10e44880c3300cd760f802`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `4311f7dc43dc69a73821fba17503aec89ac58af0b13bf4d2eff705f8f4be742c`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0921287115fad7af8f4095a0d682e7172f42a7a5bcefc930e92cb0c216ded01a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fe90511ce6e718d7c5e5d286eafbf325b05fc4145f175d58775e42e7f5f67016`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aa24bb8f7ed038889b2258dc28e768762b8d8af37f16895bdfb0c2d32e762fbd`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a6c5e223ce5d1554d3d1c21b4c59c572dc2681b404fd176d83c1b59342330f60`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `86894ef1ff4b9a38946ea71721875ef3be0e7d81738033fcc3747479f61b50d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1654.07 | 0.000766 |
| 2 | tool / search_documents / confirmed | 1828.18 | 0.000836 |
| 3 | tool / search_documents / confirmed | 1603.26 | 0.000756 |
| Консенсус | tool / search_documents / confirmed | 5085.51 | 0.002358 |

Один запуск, мс: среднее 1695.168403, min–max 1603.256833–1828.178916, σ 96.313129.

Один запуск, USD: среднее 0.000786, min–max 0.000756–0.000836, σ 0.000036.

[Журнал повторов](../../../predictions.jsonl)
