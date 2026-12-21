# Диагностика сбоя агента

- Разбор `85e778395a7248d8b1cb4515793f4748`
- Трейс `696c66a37f164f71bd809e302df79804`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'docx'}`.

Вторые причины — `search_documents` (needed)

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. doc_001 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_002 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_003 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_004 (источник: есть, снимок: есть, выдача ранжирования: есть). doc_005 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.input`, `search_documents.output.results`, `source:doc_001`, `source:format`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_002`, `source:doc_003`, `source:doc_004`, `source:doc_005`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 15.

План — до 27 попыток, 0.270 с, 0.00000 USD. Факт — 15 попыток, 0.010 с, 0.00000 USD.

Основной план — 15, резерв на ретраи — 12.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 3/3 |
| build_parse_prompt, search_documents | 3 | 3 | 3 | 0/3 |
- Без `build_parse_prompt` неверных итогов 3/3, необходимость подстановки — `needed`.
- Без `search_documents` неверных итогов 3/3, необходимость подстановки — `needed`.

Точные подстановки — в журнале, analysis_id `85e778395a7248d8b1cb4515793f4748`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S39.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `90bfafdc870da39a43e0c53c98f88ce04b14673ed9e3bf0f6165c2ed3c8a2775`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` — `/trace/session/context` (SHA-256 `d3e92f6d0f8e2ec9bbf9ce6ffc2120ab659e74e6b70a7094c3cad3642d0644f3`)
- `build_parse_prompt.output.context` — `/trace/spans/build_parse_prompt/output/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `3c4a5f2da40f5f287d3a225f682098c8a9c27c5e61ea717e8975069c3ebfc29c`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `5ef750ea9a97de1d7ddf552a493f0ea46c97974c30c798363f0ea964b91efe2f`)
- `source:doc_001` — `/source_manifest/doc_001` (SHA-256 `9493d96c229cc8ba5e107d8378c8864fee35573c870cc472d68798a76c4553e4`)
- `source:format` — `/lookups/source_formats` (SHA-256 `ce2be6882d5a05a37a6b34c8f4e2835295af0f6fc9a75ad9df93d218f506d1a0`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `4e9dfeafbf99953ac2fb9162d73395e86cb23227b3a7cd7c45156ec96d207f40`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` — `/source_manifest/doc_002` (SHA-256 `39d1e67c5a59acd0a7d6a3bfe8b7a85007153b8f74afad61d60e7e3cfc7cb5a8`)
- `source:doc_003` — `/source_manifest/doc_003` (SHA-256 `1a74474b97b0304b027ce2e1eea57ca4444f41c07f2212fb3df71d8535ee224e`)
- `source:doc_004` — `/source_manifest/doc_004` (SHA-256 `49d07f65b2df6ce22ba223e7485ceeec1c4d8d9c2c33cf1bbf3ff0a270db29eb`)
- `source:doc_005` — `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `adec53dce46147425827bbb1ae70b841204665a060ecde580dabfe4961ba1e8e`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1617.37 | 0.000700 |
| 2 | prompt / build_parse_prompt / confirmed | 1533.23 | 0.000700 |
| 3 | prompt / build_parse_prompt / confirmed | 1498.29 | 0.000700 |
| Консенсус | prompt / build_parse_prompt / confirmed | 4648.89 | 0.002100 |

Один запуск, мс: среднее 1549.631583, min–max 1498.292709–1617.374958, σ 49.979837.

Один запуск, USD: среднее 0.000700, min–max 0.000700–0.000700, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
