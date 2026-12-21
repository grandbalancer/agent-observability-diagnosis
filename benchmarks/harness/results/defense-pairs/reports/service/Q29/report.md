# Диагностика сбоя агента

- Разбор `70404a044b484bd19cada0cf9968e023`
- Трейс `435524ed9ea24d7493439922e989b696`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_059`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_059` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `источник`, `оформлению`, `практик`, `списка`. Фрагмент `5183fbb91987`, страница 1. `search_documents.output.results[doc_059].source`, `source:doc_059`, `source:doc_059.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.014 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q29.json)

- `search_documents.output.results[doc_059].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `ece835a08c1c83cc5098813c7d7a7217854a7b67230a9f55b55f4f3edd36197a`)
- `source:doc_059` из `/source_manifest/doc_059` (SHA-256 `0d5ec5d3efd9ef9f27ce92d9785daa66ec88824b984ebbc89ed991387777d658`)
- `source:doc_059.path` из `/source_manifest/doc_059/path` (SHA-256 `109e091482d64ec793c71d3a203afe578d48388b9ec7d45141c2f1330207b692`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `2f4f05ade9152b94da6bfd8c08a1184afd17fe8359fbb8af8107b7c2edd004a1`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `24ea7d0c510aa96efe7a65c66e198d8b60ff63cf76a7c7174f452541c9c8a3c1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `60f02070cfb0e357372c4c75ff3cf17e863164ae76780bc6e1298000d4a9d39e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `404c266c2b722b84380542c3d17288eeca7dc042c5e1a514f05a18caaf029c65`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f163ff9711286a8395c8f27df7a21f3878057355402371dee6329ade0bfdac7a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `799ddf200484ec9837d588b247aa6e1f0daa2d96d16fc1a706a410717a1822f1`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c6bb533f1d89f87fc983ae2fb1ab7f649e06d8797dc2dcec35c64a9386ac7862`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 2146.16 | 0.000896 |
| 2 | tool / search_documents / confirmed | 2178.91 | 0.000966 |
| 3 | tool / search_documents / confirmed | 2147.98 | 0.000846 |
| Консенсус | tool / search_documents / confirmed | 6473.05 | 0.002708 |

Один запуск, мс: среднее 2157.684292, min–max 2146.161833–2178.914334, σ 15.030180.

Один запуск, USD: среднее 0.000903, min–max 0.000846–0.000966, σ 0.000049.

[Журнал повторов](../../../predictions.jsonl)
