# Диагностика сбоя агента

- Разбор `bb5fd3325e4e411aa88ba87ba31db345`
- Трейс `a2faf5b1dd614861a552299cd475ae04`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_005`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_005 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_005`, `index:doc_005`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.039 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_005', 'doc_037', 'doc_088', 'doc_026', 'doc_060']` (count=82).

Точные подстановки — в журнале, analysis_id `bb5fd3325e4e411aa88ba87ba31db345`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H01.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `84c56b63d5725d19f99502035df83305243ccc55753a1ea7fa279949954d9445`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `07835fb5dbe3fbdca024db0af0458d1b1bfa2decbab3ff492148a02bcd809b87`)
- `source:doc_005` — `/source_manifest/doc_005` (SHA-256 `0c50f37aba398371e5b5bfcc42e0fa6338d0bec174b464a566857f3567f7f0b9`)
- `index:doc_005` — `/index_snapshot/doc_005` (SHA-256 `e6caf9cfa9f5bf7c44fb294e30b33e0fe4dd0db4387056c2fa220808205e1791`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `6296172ca4851217b69eb918582d36feffd7c3841df48f0bcdc3da851d41a895`)
- `request.complaint` — `/request/complaint` (SHA-256 `c7ddcaa1f4c61f06f378333dc6571bac3271488a3c3b1f0bd2dedb3ce4325bf4`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d5b78602c818f56f4e0b34382836031867a4348a89df4647288e2de73a1715a2`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `85934cd9ccd8cb18ac65f2e5d9d43b1b1671bf9750653431a78b9c3512471f46`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `d73cc35526bddabc5cfe8d77f00193e166a05e4dfe93a69616b54a76781cd3e2`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `9bea6551f8b33043095f32eb51e0df8cbf292caaf64a4a90697bdaf5774e0d3f`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `7c4b0548fc41a7161bc7df1ab5c4146ad3b3798ecf399278442a5a055a6bdebb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `dd63516b698b745433bcb6665bd9a6c13fe0bb36c8a566f76b351647a5bbb79f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1791.11 | 0.000608 |
| 2 | retrieval / search_documents.rank / confirmed | 3570.41 | 0.000608 |
| 3 | retrieval / search_documents.rank / confirmed | 1823.62 | 0.000608 |
| Консенсус | retrieval / search_documents.rank / confirmed | 7185.14 | 0.001824 |

Один запуск, мс: среднее 2395.046819, min–max 1791.114083–3570.405875, σ 831.210302.

Один запуск, USD: среднее 0.000608, min–max 0.000608–0.000608, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
