# Диагностика сбоя агента

- Разбор `7092bf6fdb6d467b8a7b3f1ea607fbb0`
- Трейс `398db70bd1e94ca4b57674792ad243e9`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_074`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора исключил запрошенный документ. `doc_074` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `cost`, `game`, `generator`, `idle`, `much`, `next`, `that`. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `source:doc_074`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output`, `request.complaint`, `trace.metadata.user_id`, `session.query`, `trace.metadata.now` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S60.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `487a865335b6f2418d4d2f18317c4044ad61732f153c31210a917474f9360ef9`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `511a5f303f1e9ad3e3ffe9d41c29bea4ae64a00fde93720e3d52ef70ad5a8647`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `bb08ef4593206cb88d3efab6295ec3b4152828c3e5d859a74ecdc3cdb5b919e5`)
- `source:doc_074` из `/source_manifest/doc_074` (SHA-256 `0edc714de6e88caba7fbc07094da200caad4dd2ac7a97d42d72f7074b807c347`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `05d80ea3b459562a95ffe155b0eeb8981cbaffd922fe4469c787d3d9388d019e`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `13afa28e8f575cc77e724616126070e8f6c9f7281b2e82e97a1841ce8ba9b37d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `234d9208cafb179f691532c31a0fcab28cab1b6459963083906f62e8230972d2`)
- `request.complaint` из `/request/complaint` (SHA-256 `8bb78b215eab8a95c3485e61d53ecbde62dda44da2f70ca5f7264e5a57da5a02`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `487a865335b6f2418d4d2f18317c4044ad61732f153c31210a917474f9360ef9`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d1f4c0612a5b5f890a1fa000048e5485f4e16f92863719856c05192846b7d1a8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f32317fd7fffdc0607f599034c8f8c2696c631850e10ce4ae266b19c59f306e2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 2485.04 | 0.000872 |
| 2 | model / parse_query / confirmed | 1774.77 | 0.000822 |
| 3 | model / parse_query / confirmed | 1977.94 | 0.000832 |
| Консенсус | model / parse_query / confirmed | 6237.75 | 0.002526 |

Один запуск, мс: среднее 2079.249556, min–max 1774.769000–2485.041042, σ 298.685478.

Один запуск, USD: среднее 0.000842, min–max 0.000822–0.000872, σ 0.000022.

[Журнал повторов](../../../predictions.jsonl)
