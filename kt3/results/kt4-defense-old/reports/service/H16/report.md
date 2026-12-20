# Диагностика сбоя агента

- Разбор `1751dddde4b746ec8088e0889ea10c8d`
- Трейс `002973f5e4a9455ebf3d98ff25b9d5b5`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_029` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `act`, `training`, `запустить`, `чекпоинты`. Фрагмент `829ded062614`, страница 15. `doc_073` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `act`, `training`, `скачать`. Фрагмент `a695cf70a9e1`, страница 1. `search_documents.output.results[doc_073].source`, `source:doc_073`, `source:doc_073.path`, `search_documents.output.results`, `trace.metadata.user_id`, `search_documents.output.results[doc_029].source`, `source:doc_029`, `source:doc_029.path` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.017 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H16.json)

- `search_documents.output.results[doc_073].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `fe2c6113cc313b7d09b4aa18ea48536506b7f0080b0bb4358a25b71e93e5a329`)
- `source:doc_073` из `/source_manifest/doc_073` (SHA-256 `9147c21eb83d5eedb1baedae2315f9873efaef2c0d4f01b53a4927f73e7dfb3f`)
- `source:doc_073.path` из `/source_manifest/doc_073/path` (SHA-256 `3b8d4e39d36677d85bea4189d51ea2c36f47d1be41c9a25b882d6cd86fceeebc`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b1c695b6038a6c0bf0b08d33048051c9b26d30e1c3b19a9214f20c5875f553e1`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `search_documents.output.results[doc_029].source` из `/trace/spans/search_documents/output/results/1/source` (SHA-256 `e0ac4a9eb42db1f76a6cd629ee8c67568099e8235dae9f44722bc9d0a8a4f784`)
- `source:doc_029` из `/source_manifest/doc_029` (SHA-256 `7f925def17e6cf0af4b3360e1cea0c6c4e9323b5441dab31c7bf4aed4e39b093`)
- `source:doc_029.path` из `/source_manifest/doc_029/path` (SHA-256 `9d85c756989868cc196e90dbb3460c7cd508d59b859256dc8765446238c9970f`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd7bd165087a280e07e9d24c88a609ef089b7da2f6b139c46b658a7c2aa63d84`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `62888fdf7cef3475b89c473b2372c4130ec982cc72a149e1939f1305b49823cf`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a527b375ef2536a2581c69566034ed7731eed2560c17f6e479e2fd4203afb12f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2da664867b028a5def4b81aca4ebdd5139cc7aebdf760533f8fcd1fa03417201`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1bb4f4334381bcb47f5c26514cbd03896997970462ff04e39dc39d0fe7150118`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9a71ae33ca1b7f53058917da390a2135795e74b6d50559625b4c9bc0ffa4ec78`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1225.77 | 0.000546 |
| 2 | tool / search_documents / confirmed | 2064.07 | 0.000896 |
| 3 | tool / search_documents / confirmed | 2262.93 | 0.000846 |
| Консенсус | tool / search_documents / confirmed | 5552.78 | 0.002288 |

Один запуск, мс: среднее 1850.925181, min–max 1225.769708–2262.932042, σ 449.444601.

Один запуск, USD: среднее 0.000763, min–max 0.000546–0.000896, σ 0.000155.

[Журнал повторов](../../../predictions.jsonl)
