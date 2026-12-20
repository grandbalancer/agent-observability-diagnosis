# Диагностика сбоя агента

- Разбор `ca76f99d3f17490d961972c6a96e1a32`
- Трейс `6a7c5a9d9e944fbcb07852d3784c427c`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_005`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2026`, `iclr`, `learning`, `reinforcement`, `vla`. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_005`, `index:doc_005`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.016 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_005', 'doc_037', 'doc_088', 'doc_026', 'doc_060']` (count=82).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H01.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `84c56b63d5725d19f99502035df83305243ccc55753a1ea7fa279949954d9445`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `07835fb5dbe3fbdca024db0af0458d1b1bfa2decbab3ff492148a02bcd809b87`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `db36aa7266098f147ab7eebf5306a16da3daab5c5bd0cb2b958bb50cc0f309a8`)
- `index:doc_005` из `/index_snapshot/doc_005` (SHA-256 `e6caf9cfa9f5bf7c44fb294e30b33e0fe4dd0db4387056c2fa220808205e1791`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `6296172ca4851217b69eb918582d36feffd7c3841df48f0bcdc3da851d41a895`)
- `request.complaint` из `/request/complaint` (SHA-256 `c7ddcaa1f4c61f06f378333dc6571bac3271488a3c3b1f0bd2dedb3ce4325bf4`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d5b78602c818f56f4e0b34382836031867a4348a89df4647288e2de73a1715a2`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `85934cd9ccd8cb18ac65f2e5d9d43b1b1671bf9750653431a78b9c3512471f46`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d73cc35526bddabc5cfe8d77f00193e166a05e4dfe93a69616b54a76781cd3e2`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9bea6551f8b33043095f32eb51e0df8cbf292caaf64a4a90697bdaf5774e0d3f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `7c4b0548fc41a7161bc7df1ab5c4146ad3b3798ecf399278442a5a055a6bdebb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `dd63516b698b745433bcb6665bd9a6c13fe0bb36c8a566f76b351647a5bbb79f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1276.49 | 0.000578 |
| 2 | retrieval / search_documents.rank / confirmed | 1162.64 | 0.000578 |
| 3 | retrieval / search_documents.rank / confirmed | 1817.31 | 0.000838 |
| Консенсус | retrieval / search_documents.rank / confirmed | 4256.44 | 0.001994 |

Один запуск, мс: среднее 1418.813931, min–max 1162.643625–1817.312459, σ 285.588063.

Один запуск, USD: среднее 0.000665, min–max 0.000578–0.000838, σ 0.000123.

[Журнал повторов](../../../predictions.jsonl)
