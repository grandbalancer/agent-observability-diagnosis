# Диагностика сбоя агента

- Разбор `7c91d4ead68f47ada098440c33ea2c05`
- Трейс `5d1c381d1db04cf8b00efa66c79da503`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_062`.

Отклонено при проверке по источнику — `filters.doc_type`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_062 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_062` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.019 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_062']` (count=1).

Точные подстановки — в журнале, analysis_id `7c91d4ead68f47ada098440c33ea2c05`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H02.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_062` — `/source_manifest/doc_062` (SHA-256 `850d3007b70b3f31ef3a83d79d50185224d07a85ff558e634f077d44ebfe9b6e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d3cb6f3485428864c77d6a7f1cb09ed5f07dca331738a456f2db7b77e591673b`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `09c172e8fa63cd13cfd7f3d1e6fb988f087f00244090e0b99651deb5fc9580e5`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 13028.91 | 0.009122 |
| 2 | retrieval / search_documents.rank / probable | 8281.12 | 0.009082 |
| 3 | retrieval / search_documents.rank / probable | 12336.63 | 0.009152 |
| Консенсус | retrieval / search_documents.rank / probable | 33646.65 | 0.027356 |

Один запуск, мс: среднее 11215.550764, min–max 8281.117459–13028.908292, σ 2094.116778.

Один запуск, USD: среднее 0.009119, min–max 0.009082–0.009152, σ 0.000029.

[Журнал повторов](../../../predictions.jsonl)
