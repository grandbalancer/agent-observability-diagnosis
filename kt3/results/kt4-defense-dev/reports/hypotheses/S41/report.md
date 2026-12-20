# Диагностика сбоя агента

- Разбор `1b4304a1b09a430683016c193e6b9214`
- Трейс `6e93de38f1c94049ba228fb2517a89c3`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2026`. `doc_006` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2026`. `doc_007` в источнике есть, в индексе есть, в выдаче ранжирования нет. `doc_008` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_005`, `index:doc_005`, `source:doc_006`, `index:doc_006`, `source:doc_007`, `index:doc_007`, `source:doc_008`, `index:doc_008`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S41.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `bb9a997090aeff70a8f8ada45a35bcafd851f719b7596e2ced18443d96924ada`)
- `index:doc_005` из `/index_snapshot/doc_005` (SHA-256 `453d9fe1169b1b61a67f4805eecbcbe57707c1fa9af6e17f5063e96423727409`)
- `source:doc_006` из `/source_manifest/doc_006` (SHA-256 `30328aac82f71c2a83f971057b41906a7a1889b1d687e126d60b407412bf5acb`)
- `index:doc_006` из `/index_snapshot/doc_006` (SHA-256 `1751c1f4ccbd02b59a9df3a2a29b661e6865ef7158992e6f20bad9b8f232d4eb`)
- `source:doc_007` из `/source_manifest/doc_007` (SHA-256 `cfcc49545119b9f5b508654ef742d1c5fc52449cba92ea16ff917b0bc86d0e4f`)
- `index:doc_007` из `/index_snapshot/doc_007` (SHA-256 `7199352bf23f4bc0562b9165a4b349b405016f2e3f754c96006914f49fd1d5f0`)
- `source:doc_008` из `/source_manifest/doc_008` (SHA-256 `bda28b62b6377f18c2a93b71a9b2558f5bdaa109d67ac2970e0395f44f2f7750`)
- `index:doc_008` из `/index_snapshot/doc_008` (SHA-256 `c21b5933f321478ef0f06ae859470597168931df544a9a707149271ccf62ae11`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `b3d9d83cbb03643f08f857bd7cc22ae421abb6a79bf2050b70f3a951e92fda9b`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `d92ed77794a9fe5472a49742625aac4114f00d2be81bc8c3fd85508282d451ce`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `33490fa213e4da76c6e083e8e1ab2f28a28d4ce0e138ecad153ae25889c90251`)
- `request.complaint` из `/request/complaint` (SHA-256 `25f092ce2c10b92be97ca1cc115983d57f1de37369796d7a86b619891240419a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a56aeb84908525256c9c497691508f01ed041f9750301d33886bb83ee2a70c75`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `44e8dd5273b2641aa7bd28237d87254ac9404ac7c21ad749e05eaa1215ca7772`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1814.97 | 0.000944 |
| 2 | retrieval / search_documents.rank / probable | 2249.59 | 0.001014 |
| 3 | retrieval / search_documents.rank / probable | 2379.81 | 0.000894 |
| Консенсус | retrieval / search_documents.rank / probable | 6444.38 | 0.002852 |

Один запуск, мс: среднее 2148.125208, min–max 1814.971125–2379.812583, σ 241.499604.

Один запуск, USD: среднее 0.000951, min–max 0.000894–0.001014, σ 0.000049.

[Журнал повторов](../../../predictions.jsonl)
