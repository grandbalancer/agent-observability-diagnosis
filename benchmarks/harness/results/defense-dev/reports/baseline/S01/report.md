# Диагностика сбоя агента

- Разбор `70f217e97d8745b1b102b155ce9e3fd6`
- Трейс `0f367b01ef2b4c479dbfa0ded541b429`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_049`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Файл, названный в жалобе, есть в источнике и отсутствует в выдаче. `doc_049` в источнике есть, в индексе нет, в выдаче ранжирования нет. Слова после нормализации `headscale`, `lab`, `vpn`, `подключ`, `через`. `search_documents.output.results`, `source:doc_049`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S01.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `160032c8282be79ee7ff968e75bd20f2c16a1203fd8d41bd5c47160be1a56eb0`)
- `source:doc_049` из `/source_manifest/doc_049` (SHA-256 `e40ad778fee4dd0dac800996b97b72d2c1228488395a9d29f7144b1c3b531d92`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `f3a59e4559a970c06401526901930d41fef70e7d9a8026442a96281075a1cc1e`)
- `request.complaint` из `/request/complaint` (SHA-256 `82bf49bf4972121270346843507c45db75c4fb08c5c50f508ec440e9f6fc43f8`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `1dc9501f97db57d581b8e165d75cd770066e530b2870e02372d8f9a664b595d8`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1521d11812d4b02fadd0acde56559388f72febaa49abb18b4562149514796c72`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `9b98eaf6988d5dc011d1e6356846b6146ddcfd970beb5e5e858969ac0bb8c353`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `d3945c202409c4834717ddd897cfdfde30231a1738a71ff8e2ae23461d371c97`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `bda4d9cc8bb3b1d499a6a880f5ba09bd7502f6e08a64f793ceb203453a8260bf`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4471bb21f8e0ca85f0c140ea42394dfb6f16df4399d21120e030c0d569e67564`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4.10 | 0.000000 |
| 2 | retrieval / search_documents.rank / probable | 3.42 | 0.000000 |
| 3 | retrieval / search_documents.rank / probable | 3.69 | 0.000000 |
| Консенсус | retrieval / search_documents.rank / probable | 11.20 | 0.000000 |

Один запуск, мс: среднее 3.734889, min–max 3.415167–4.099042, σ 0.280953.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
