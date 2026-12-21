# Диагностика сбоя агента

- Разбор `2d3aa87d0b754793bf219e7c6a017872`
- Трейс `ac9b7ffdacdd47c1af988d674206566b`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_002`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_002` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `diffusion`. Фрагмент `40a05d7826ac`, страница 1. `search_documents.output.results[doc_002].source`, `source:doc_002`, `source:doc_002.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S61.json)

- `search_documents.output.results[doc_002].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `17b8bbe5a2863f8e4567f666fa7989ada030968bc3319551b6c86c514c366482`)
- `source:doc_002` из `/source_manifest/doc_002` (SHA-256 `f1f295acf04a20c5242fe6aa24c9f15ec478ff7b8e2fa67841ae08292a6c33f9`)
- `source:doc_002.path` из `/source_manifest/doc_002/path` (SHA-256 `0419fde923242d8cfdae910fdd5fb44c8c70b0716be6a34675d9d3ffed893896`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `216253867b5f414088a9ee4c696b1484d9b845cbd6aff1bb6c9e5535d4ab8d1d`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `f02d1af1be18413c0a1ae7f7c716837e7ca794323eca637ab176b93e4cf332e3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1f98d76e832d3a49d7e5e53b1d2718ed10d6a34dd1d8840ec48f996a62732125`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `6ec62457dd3557897facccf8444abc55f6a70e47a83d07ea22ffc366a86bacf7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c4810aefef73947b7899b489d38ccdfb7b882070e8b159d443303a56448c801c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `24664251c374c67bea600f6bd5878cbdccd363c85e12af3566f2928b5e3cac5e`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `36c66374deb8c08f2b88416bcf1c8ab86868d4d8c0de1fa9e64ef44119c4b015`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 2152.77 | 0.001104 |
| 2 | tool / search_documents / probable | 1679.68 | 0.000784 |
| 3 | tool / search_documents / probable | 1068.34 | 0.000564 |
| Консенсус | tool / search_documents / probable | 4900.79 | 0.002452 |

Один запуск, мс: среднее 1633.597556, min–max 1068.341584–2152.767500, σ 443.912779.

Один запуск, USD: среднее 0.000817, min–max 0.000564–0.001104, σ 0.000222.

[Журнал повторов](../../../predictions.jsonl)
