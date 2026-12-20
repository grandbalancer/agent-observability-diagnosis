# Диагностика сбоя агента

- Разбор `a17deb30c76243b6a1013ec4d5d31fb2`
- Трейс `6a7c5a9d9e944fbcb07852d3784c427c`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_005`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Файл, названный в жалобе, есть в источнике и отсутствует в выдаче. `doc_005` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `2026`, `iclr`, `learning`, `reinforcement`, `vla`. `search_documents.output.results`, `source:doc_005`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H01.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `84c56b63d5725d19f99502035df83305243ccc55753a1ea7fa279949954d9445`)
- `source:doc_005` из `/source_manifest/doc_005` (SHA-256 `db36aa7266098f147ab7eebf5306a16da3daab5c5bd0cb2b958bb50cc0f309a8`)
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
| 1 | retrieval / search_documents.rank / probable | 5.35 | 0.000000 |
| 2 | retrieval / search_documents.rank / probable | 5.60 | 0.000000 |
| 3 | retrieval / search_documents.rank / probable | 5.23 | 0.000000 |
| Консенсус | retrieval / search_documents.rank / probable | 16.18 | 0.000000 |

Один запуск, мс: среднее 5.394556, min–max 5.229000–5.601875, σ 0.155064.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
