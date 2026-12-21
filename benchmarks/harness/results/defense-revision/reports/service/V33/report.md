# Диагностика сбоя агента

- Разбор `9efeee2c398f4c4893be9765fa593851`
- Трейс `81f7c80244f7499c8d68f2533eadba72`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Ответ после замены прошёл проверку. В журнале остались ошибки вызовов `search_documents`.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

Дополнительные шаги с ошибкой `search_documents` (needed)

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. `doc_001` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c205d0a60090`, страница 1. `doc_002` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `этой`. Фрагмент `40a05d7826ac`, страница 1. `doc_003` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `этой`. Фрагмент `67f297f81c92`, страница 1. `doc_004` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `a1cce3ad9817`, страница 1. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `f9f2d6ff38b0`, страница 1. `search_documents.input`, `search_documents.output.results`, `source:doc_001`, `source:format`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_002`, `source:doc_003`, `source:doc_004`, `source:doc_005`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 15 из 27, 0.012 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 3/3 |
| build_parse_prompt, search_documents | 3 | 3 | 3 | 0/3 |
- Без `build_parse_prompt` неверных итогов 3/3, статус подстановки `needed`.
- Без `search_documents` неверных итогов 3/3, статус подстановки `needed`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V33.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a5629487473074ff7f34a4933ff9799dec25cd8903e4d0f026a5d8b60e439e2a`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `1eb1a40da4d49d7c1983497cad185421aa63956eb6cc7f5d040d3a0a66e9668d`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `3c4a5f2da40f5f287d3a225f682098c8a9c27c5e61ea717e8975069c3ebfc29c`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4550ab28c8a877004eb4c4182b7c355ce9c3de6700f97fbb6f3940730f3d34d2`)
- `source:doc_001` из `/source_manifest/doc_001` (SHA-256 `54cf6f3cd580eee20b298513433c33fb009826d07175f3b81cd94406626ba3e8`)
- `source:format` из `/lookups/source_formats` (SHA-256 `ce2be6882d5a05a37a6b34c8f4e2835295af0f6fc9a75ad9df93d218f506d1a0`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `4e9dfeafbf99953ac2fb9162d73395e86cb23227b3a7cd7c45156ec96d207f40`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` из `/source_manifest/doc_002` (SHA-256 `0d3c2ee69bdb60af3c7f33a37b9ea01652e77e431bba7bd7a3e564822e40a0f5`)
- `source:doc_003` из `/source_manifest/doc_003` (SHA-256 `7ec1b6b52e1986040c01d0f6d1a07aa0edcd7dff1f2bc6b204ffee235cce2242`)
- `source:doc_004` из `/source_manifest/doc_004` (SHA-256 `66d26907711e7e8f157501ca6cc71edf77b2210e8453b38f7984e1a73da85991`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `ebfb143f5a715cef27f058f4f89b498352270567e2bbb0a5cb388965f2e64571`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `41330a9a537365cf786492c98ddb17a2a7d37b187c4bf93eed4b5d45b4287b7d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ba85659079608293aa7c5c945282b8d78bd4c32e2ea21bbce1805f842825ce17`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ab442cfbfc3f6684ea394aed06876ae169c7779c36516fca80de7f36bade78fb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 3160.16 | 0.001498 |
| 2 | prompt / build_parse_prompt / confirmed | 3128.73 | 0.001508 |
| 3 | prompt / build_parse_prompt / confirmed | 5079.42 | 0.002418 |
| Консенсус | prompt / build_parse_prompt / confirmed | 11368.31 | 0.005424 |

Один запуск, мс: среднее 3789.435389, min–max 3128.730917–5079.416083, σ 912.244330.

Один запуск, USD: среднее 0.001808, min–max 0.001498–0.002418, σ 0.000431.

[Журнал повторов](../../../predictions.jsonl)
