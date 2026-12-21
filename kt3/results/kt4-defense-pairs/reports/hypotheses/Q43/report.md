# Диагностика сбоя агента

- Разбор `84caff3ef85d46a4a3a52cf3837b34f6`
- Трейс `1591c24ced074af8a1e22dfa7f13d10f`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_013`.

Дополнительные шаги с ошибкой `compose_answer` (unchecked)

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_013` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_013`, `index:doc_013`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q43.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_013` из `/source_manifest/doc_013` (SHA-256 `3497c5a6be3d7bd8c9cacc1b02c14040de658b33a6f2f943226d9f1f47d86762`)
- `index:doc_013` из `/index_snapshot/doc_013` (SHA-256 `f66f6a06b2e261197e01772692fd4146d7c75e449401545a6f20015d12eebaa0`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `556b7fcfce11c681ad4178ad3a207fc6270fbf9c20af7310e0d3d31b0698f8e2`)
- `request.complaint` из `/request/complaint` (SHA-256 `9525f36cc23017acdb186e11be51c254a99bc56f76fc9f7ae480b03c35c5993e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c7fc6e16bbbd1c715c138efed0917d75d21beca87798027fb7af308628733e38`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `102fda03f7ab94c956afc8a210cb93aa208d4008fe074460f9139dd362c0a285`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e8e24164dbca1f76f20a1e2b730e823df4eecde9272e1264ca46ecaa40838e06`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c1736a2fd264582e033ad5072b3ad6e21b107e261c31c710cfc34f6dfa52a16b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1309.94 | 0.000662 |
| 2 | retrieval / search_documents.rank / probable | 5366.01 | 0.001892 |
| 3 | retrieval / search_documents.rank / probable | 1205.93 | 0.000662 |
| Консенсус | retrieval / search_documents.rank / probable | 7881.88 | 0.003216 |

Один запуск, мс: среднее 2627.292458, min–max 1205.930916–5366.006792, σ 1937.028929.

Один запуск, USD: среднее 0.001072, min–max 0.000662–0.001892, σ 0.000580.

[Журнал повторов](../../../predictions.jsonl)
