# Диагностика сбоя агента

- Разбор `d13c44fad3e5457198ebfb856cd8f52b`
- Трейс `31c6b54fefb74a278db51222933cf049`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_023`.

Отклонено при проверке по источнику — `filters.content_date`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_023 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_023` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.008 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_023', 'doc_024']` (count=2).

Точные подстановки — в журнале, analysis_id `d13c44fad3e5457198ebfb856cd8f52b`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S55.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `09b18602cf4c529d916b1d38911153b8322fc5dd1de68893fdd9a923d4c7bb92`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_023` — `/source_manifest/doc_023` (SHA-256 `4bdceb396c4ab95456e94d78e3ff4db738b7c491816a000a0f0947b98e241674`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `45bb60e650cfef71da590b599ecb2f3716dbcd16772b59f73846e49561fa368a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `8befa9c101944a372c33bc7c16327f59821affe3ad3185ca07fdd0286d577b37`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `27ebdc9e9960a7b2214179ed0b0bec04e3a7228b8a3394cb1778d0420e7c19dc`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `e6423423daf76f0e3aece7d58d68beeb38885354df7d3dfe0f91e8b4fa163749`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `158e0cbe8396c1e26842d8373b65faba25c6d5369972dedc443d274a0fd82401`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0e1c4d59ecdc8a4c2b59c1537c32e3a1beaa28da457a1a8d13597ae9fd976a96`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 8023.30 | 0.008194 |
| 2 | retrieval / search_documents.rank / probable | 5625.26 | 0.008554 |
| 3 | retrieval / search_documents.rank / probable | 5880.05 | 0.008194 |
| Консенсус | retrieval / search_documents.rank / probable | 19528.61 | 0.024942 |

Один запуск, мс: среднее 6509.536292, min–max 5625.259917–8023.296333, σ 1075.432294.

Один запуск, USD: среднее 0.008314, min–max 0.008194–0.008554, σ 0.000170.

[Журнал повторов](../../../predictions.jsonl)
