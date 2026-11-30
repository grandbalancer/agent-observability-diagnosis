# Диагностика сбоя агента

- Разбор `f645d90f969746df90bbd572aac947f1`
- Трейс `b7dc7569632343e1b5e58fd0e8a1b691`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_005`, `index:doc_005`, `source:doc_006`, `index:doc_006`, `source:doc_007`, `index:doc_007`, `source:doc_008`, `index:doc_008`, `index:idx-2026-10-23-a` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Точные значения подстановки сохранены в журнале, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S41.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_005` — `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `index:doc_005` — `/index_snapshot/doc_005` (SHA-256 `453d9fe1169b1b61a67f4805eecbcbe57707c1fa9af6e17f5063e96423727409`)
- `source:doc_006` — `/source_manifest/doc_006` (SHA-256 `e2d181432470d73087d25f393c10bed3ac9ecc8a990edd1fca9de9d813bc6a3f`)
- `index:doc_006` — `/index_snapshot/doc_006` (SHA-256 `1751c1f4ccbd02b59a9df3a2a29b661e6865ef7158992e6f20bad9b8f232d4eb`)
- `source:doc_007` — `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `index:doc_007` — `/index_snapshot/doc_007` (SHA-256 `7199352bf23f4bc0562b9165a4b349b405016f2e3f754c96006914f49fd1d5f0`)
- `source:doc_008` — `/source_manifest/doc_008` (SHA-256 `bda28b62b6377f18c2a93b71a9b2558f5bdaa109d67ac2970e0395f44f2f7750`)
- `index:doc_008` — `/index_snapshot/doc_008` (SHA-256 `c21b5933f321478ef0f06ae859470597168931df544a9a707149271ccf62ae11`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `b3d9d83cbb03643f08f857bd7cc22ae421abb6a79bf2050b70f3a951e92fda9b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a56aeb84908525256c9c497691508f01ed041f9750301d33886bb83ee2a70c75`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `44e8dd5273b2641aa7bd28237d87254ac9404ac7c21ad749e05eaa1215ca7772`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

[Журнал повторов](../../../predictions.jsonl)
