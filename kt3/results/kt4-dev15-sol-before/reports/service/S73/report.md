# Диагностика сбоя агента

- Разбор `8d500fd78a0c4ad5af64ac5b218c3b5a`
- Трейс `3d9452918d2945718121a10f60781663`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_013`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. doc_013 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_013`, `index:doc_013`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_013', 'doc_028']` (count=2).

Точные подстановки — в журнале, analysis_id `8d500fd78a0c4ad5af64ac5b218c3b5a`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S73.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `c957ac1dc74e95f81140783122595a2624ba147928ba2edd19f809c5e630a98e`)
- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `0d979a7fa9f4dfdd38c475ff6370bbd03f17d7a959355c17d22318d1ea6ab7b6`)
- `source:doc_013` — `/source_manifest/doc_013` (SHA-256 `3497c5a6be3d7bd8c9cacc1b02c14040de658b33a6f2f943226d9f1f47d86762`)
- `index:doc_013` — `/index_snapshot/doc_013` (SHA-256 `f66f6a06b2e261197e01772692fd4146d7c75e449401545a6f20015d12eebaa0`)
- `index:idx-2026-10-23-a` — `/index_snapshot` (SHA-256 `9a9954240106a898d3aba232520e0bca59266cfd37588d280fd9c8c21da5a9ac`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` — `/trace/session/query` (SHA-256 `80646079cb75d5bf52d8f0ae90264d474c250348791d118ee56a5480b02681ab`)
- `request.complaint` — `/request/complaint` (SHA-256 `91fe9c0c92c00d5b23301479f29cbecef9fab3edfe7c5a017a31eb2399bea751`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `eb80f6cd74223df857d757bc35aab5ce62f24a165ab3bf3e0007604d57118cf5`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fcd119b2c0616c913cabcd50e2035f23be31d1fc0c2948946b8660d0f025be15`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7c35a5dd703d2774f9525ca263c5b71ff7790daaeacd9e4c99eba3692ce41425`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `aeb5c20145b6e946fc010ff27ee7d2f70a0692290109297199f93a25b988cfe0`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `f70fa41534524cc13293f22aa831faf47e631f4ad95d413e9cabcbb6dfcf7838`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `632a630b45cc3262aadec68612bea1ff8839a82fb7202159fc12fc41062d11d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 2751.75 | 0.000608 |
| 2 | retrieval / search_documents.rank / confirmed | 2544.22 | 0.000608 |
| 3 | retrieval / search_documents.rank / confirmed | 1928.48 | 0.000608 |
| Консенсус | retrieval / search_documents.rank / confirmed | 7224.46 | 0.001824 |

Один запуск, мс: среднее 2408.152917, min–max 1928.482750–2751.753458, σ 349.599649.

Один запуск, USD: среднее 0.000608, min–max 0.000608–0.000608, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
