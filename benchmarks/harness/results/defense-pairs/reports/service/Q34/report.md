# Диагностика сбоя агента

- Разбор `ddaadcf175b44800b9921a4f9a0a7ad6`
- Трейс `b5e16eba4088459ba4c4787462b5a528`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_068`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_068` в источнике есть, в индексе нет, в выдаче ранжирования нет. Слова после нормализации `contract`, `feasible`, `task`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_068`, `index:doc_068`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_068']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q34.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_068` из `/source_manifest/doc_068` (SHA-256 `f157878c083e84101f563b3b8dfe7fd41ffa26309c58b9ebe4958c36e5a011d0`)
- `index:doc_068` из `/lookups/index_presence/doc_068` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `8dd1cf2553a46451c710c0fdfc8976536618a785252db0adbd866f9b8ed6bf5e`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `cd9d415882fd54bc19e92d57c01d451e8c30f2c1259ce73eedd251cbf5f6ccc5`)
- `request.complaint` из `/request/complaint` (SHA-256 `a9282fff27330b9b1a1b6fadff1a542fe2e390ed19783b86c9565ff2f3a6eb3d`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6500239caca69e6d339ee5f0c1bc411497e94f44595fba476a5c29ffdbe0f555`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `059c22028f2825c79b803c58437df97b847f588b192cc1fd598dfe9608607f8a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1589.80 | 0.000768 |
| 2 | retrieval / search_documents.rank / confirmed | 2181.82 | 0.000978 |
| 3 | retrieval / search_documents.rank / confirmed | 1891.15 | 0.000928 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5662.77 | 0.002674 |

Один запуск, мс: среднее 1887.590708, min–max 1589.804750–2181.820333, σ 241.702432.

Один запуск, USD: среднее 0.000891, min–max 0.000768–0.000978, σ 0.000090.

[Журнал повторов](../../../predictions.jsonl)
