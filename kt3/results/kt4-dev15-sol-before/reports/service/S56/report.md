# Диагностика сбоя агента

- Разбор `c6e7eb2ea07249ae921ee7f71544ebe6`
- Трейс `c58f4be5ba8f4317adb8733112070997`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_019`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_019 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_019` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.007 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_019']` (count=1).

Точные подстановки — в журнале, analysis_id `c6e7eb2ea07249ae921ee7f71544ebe6`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S56.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_019` — `/source_manifest/doc_019` (SHA-256 `592387b59301533c042291579dc49b0afd0f6087df954039e3afc2407725ce76`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `657c0317b167af0d48bbdcb9300e528bfa88f77d591537f4adb421efe713d839`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fe2cf8f7ad0596571b08d329c002bdc96d7edefee49d668520be7a7396b99a00`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4167.68 | 0.007948 |
| 2 | retrieval / search_documents.rank / probable | 6703.56 | 0.008178 |
| 3 | retrieval / search_documents.rank / probable | 3889.30 | 0.007948 |
| Консенсус | retrieval / search_documents.rank / probable | 14760.53 | 0.024074 |

Один запуск, мс: среднее 4920.178181, min–max 3889.298500–6703.559292, σ 1266.151585.

Один запуск, USD: среднее 0.008025, min–max 0.007948–0.008178, σ 0.000108.

[Журнал повторов](../../../predictions.jsonl)
