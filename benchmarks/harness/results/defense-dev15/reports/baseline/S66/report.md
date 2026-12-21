# Диагностика сбоя агента

- Разбор `271caf0c679a44978d05d7588d1e582d`
- Трейс `2530e91ad77b4377a3b3d2d9c669f512`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_076`, фильтры `{'source_type': 'url'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Файл, названный в жалобе, есть в источнике и отсутствует в выдаче. `doc_076` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `miniaudio`. `search_documents.output.results`, `source:doc_076`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S66.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_076` из `/source_manifest/doc_076` (SHA-256 `76c629130d489102274c259acc7f18a98c0fc817ca127b62689f31a31ea6e37c`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `1238fe60a57d3e2f0f319b33cdf3b1476895901e1fdfcb20ebdeceb5610206e5`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `c9094f8ab2aa71520b22d6e7c3854d022369624721af6d98aae0f19e7399e7f6`)
- `request.complaint` из `/request/complaint` (SHA-256 `b444f8403bde68701ba70880571493d8ebe65824c5679977effc6eba817e1ab5`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5650f78173f51c7e3eba550ccdeaac33df30bf364dc2099fd70672d4cf26117c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 3.04 | 0.000000 |
| 2 | retrieval / search_documents.rank / probable | 2.42 | 0.000000 |
| 3 | retrieval / search_documents.rank / probable | 2.69 | 0.000000 |
| Консенсус | retrieval / search_documents.rank / probable | 8.15 | 0.000000 |

Один запуск, мс: среднее 2.716333, min–max 2.416333–3.037917, σ 0.254219.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
