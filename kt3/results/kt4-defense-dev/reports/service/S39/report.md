# Диагностика сбоя агента

- Разбор `d08370a2c1ae48998515071bfb8049dc`
- Трейс `0bf965e01a394338bbc5e0ada428dae9`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

Дополнительные шаги с ошибкой `search_documents` (needed)

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Выдача нарушает фильтр или область доступа. База получила другие аргументы, чем поисковый инструмент. `doc_001` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `c205d0a60090`, страница 1. `doc_002` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `40a05d7826ac`, страница 1. `doc_003` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `67f297f81c92`, страница 1. `doc_004` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `a1cce3ad9817`, страница 1. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования есть. Фрагмент `f9f2d6ff38b0`, страница 1. `search_documents.input`, `search_documents.output.results`, `source:doc_001`, `source:format`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_002`, `source:doc_003`, `source:doc_004`, `source:doc_005`, `search_documents.db.query.input` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 15 из 27, 0.017 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 3/3 |
| build_parse_prompt, search_documents | 3 | 3 | 3 | 0/3 |
- Без `build_parse_prompt` неверных итогов 3/3, статус подстановки `needed`.
- Без `search_documents` неверных итогов 3/3, статус подстановки `needed`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S39.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `90bfafdc870da39a43e0c53c98f88ce04b14673ed9e3bf0f6165c2ed3c8a2775`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `d3e92f6d0f8e2ec9bbf9ce6ffc2120ab659e74e6b70a7094c3cad3642d0644f3`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `3c4a5f2da40f5f287d3a225f682098c8a9c27c5e61ea717e8975069c3ebfc29c`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5ef750ea9a97de1d7ddf552a493f0ea46c97974c30c798363f0ea964b91efe2f`)
- `source:doc_001` из `/source_manifest/doc_001` (SHA-256 `7d3347b84ffec7495a6683fcdf4e8a6466137c4449aa7d978ed136cf063afddf`)
- `source:format` из `/lookups/source_formats` (SHA-256 `ce2be6882d5a05a37a6b34c8f4e2835295af0f6fc9a75ad9df93d218f506d1a0`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `4e9dfeafbf99953ac2fb9162d73395e86cb23227b3a7cd7c45156ec96d207f40`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_002` из `/source_manifest/doc_002` (SHA-256 `5949427608f6e9f64698c0b0d135ef28a05e9829fa10528080da91cc08b1f99a`)
- `source:doc_003` из `/source_manifest/doc_003` (SHA-256 `8a7869cb932f93d6af12ee61be1f8156f600e38e20648c0c374c0bed1ea8bdd1`)
- `source:doc_004` из `/source_manifest/doc_004` (SHA-256 `44e367528e482a72b8ad62ad6ea08911d1b61aaf6f3e269f03c2416264856b95`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `f05692d08edd1b1c3476fef49542e4e0a5268c0a8d8e9f11cacadf44800468bb`)
- `search_documents.db.query.input` из `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `365308040bba307695832a5d7173cd49f16eb577ae5e14b553f768031fa1de7d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `adec53dce46147425827bbb1ae70b841204665a060ecde580dabfe4961ba1e8e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 2633.99 | 0.001280 |
| 2 | prompt / build_parse_prompt / confirmed | 3078.27 | 0.001400 |
| 3 | prompt / build_parse_prompt / confirmed | 2843.88 | 0.001330 |
| Консенсус | prompt / build_parse_prompt / confirmed | 8556.14 | 0.004010 |

Один запуск, мс: среднее 2852.045292, min–max 2633.992625–3078.266750, σ 181.466106.

Один запуск, USD: среднее 0.001337, min–max 0.001280–0.001400, σ 0.000049.

[Журнал повторов](../../../predictions.jsonl)
