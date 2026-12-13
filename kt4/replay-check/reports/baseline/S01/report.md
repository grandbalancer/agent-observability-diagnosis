# Диагностика сбоя агента

- Разбор `b0193c3631334d16b11e9a751c0147bd`
- Трейс `ec42d3e6a6bc44099b6d91f7f3632762`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_049`.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Файл, названный в жалобе, есть в источнике и отсутствует в выдаче. doc_049 (источник: есть, снимок: нет, выдача ранжирования: нет). `search_documents.output.results`, `source:doc_049`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S01.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `160032c8282be79ee7ff968e75bd20f2c16a1203fd8d41bd5c47160be1a56eb0`)
- `source:doc_049` — `/source_manifest/doc_049` (SHA-256 `5fbcef396b18eae1e76265ed3a5a919b55a20b9886b1ec7a54bb0490c52f224c`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `f3a59e4559a970c06401526901930d41fef70e7d9a8026442a96281075a1cc1e`)
- `request.complaint` — `/request/complaint` (SHA-256 `82bf49bf4972121270346843507c45db75c4fb08c5c50f508ec440e9f6fc43f8`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `1dc9501f97db57d581b8e165d75cd770066e530b2870e02372d8f9a664b595d8`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `1521d11812d4b02fadd0acde56559388f72febaa49abb18b4562149514796c72`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `9b98eaf6988d5dc011d1e6356846b6146ddcfd970beb5e5e858969ac0bb8c353`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `d3945c202409c4834717ddd897cfdfde30231a1738a71ff8e2ae23461d371c97`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `bda4d9cc8bb3b1d499a6a880f5ba09bd7502f6e08a64f793ceb203453a8260bf`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `4471bb21f8e0ca85f0c140ea42394dfb6f16df4399d21120e030c0d569e67564`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 2.70 | 0.000000 |
| 2 | retrieval / search_documents.rank / probable | 1.64 | 0.000000 |
| 3 | retrieval / search_documents.rank / probable | 1.59 | 0.000000 |
| Консенсус | retrieval / search_documents.rank / probable | 5.93 | 0.000000 |

Один запуск, мс: среднее 1.976236, min–max 1.589542–2.700500, σ 0.512524.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
