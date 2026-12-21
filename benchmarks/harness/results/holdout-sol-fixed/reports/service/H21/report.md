# Диагностика сбоя агента

- Разбор `d9ec856109074065b65f18c115e1c35e`
- Трейс `e26cf01036c94832aa2349442e14cae8`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_036`, `doc_038`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. doc_036 (источник: есть, снимок: есть, выдача ранжирования: нет). doc_038 (источник: есть, снимок: есть, выдача ранжирования: нет). `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_036`, `source:doc_038` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.020 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

Эталон ранжирования по источнику и фильтрам: `['doc_036', 'doc_038', 'doc_071', 'doc_039']` (count=4).

Точные подстановки — в журнале, analysis_id `d9ec856109074065b65f18c115e1c35e`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H21.json)

- `search_documents.rank.output.doc_ids` — `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `1cda342bd3f311205eaf02ae0e557d75cbc6d030bc93fc0efb92ba87d644469a`)
- `search_documents.input.filters` — `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_036` — `/source_manifest/doc_036` (SHA-256 `06c578d057354e3e47e2fa4197e806f58fe252aa958776f55015460201878d0c`)
- `source:doc_038` — `/source_manifest/doc_038` (SHA-256 `fc30a927ffe851162287de7e7f72a98aab140e78e1a96248c0621e01cb8d9719`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d7f0dfaac5a112cf10c328eac70f0bcd91c67270c6fba694e84fabd6f48ff44f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `20b5e0a4cb4cf90f72485d07852225cc5ff22b9f0c15c2b40e344eb0419b453c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `69be2451688d9dda165897775d676ae54c1e23480e5ea9b019ec3411adfd7aea`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `5348bf3ce962dbba899f42da434084e752b95880c6e0517513a6105e117ba69f`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `205cf62e4b725cccd3350437feeae8b20295483614dd74af717951aeafe97d85`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `41771a96bfd38599ed97ec3bc838580a519a2e619964bff5217f791e727310f7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 6354.67 | 0.008170 |
| 2 | retrieval / search_documents.rank / probable | 5067.88 | 0.007930 |
| 3 | retrieval / search_documents.rank / probable | 5045.44 | 0.008170 |
| Консенсус | retrieval / search_documents.rank / probable | 16467.99 | 0.024270 |

Один запуск, мс: среднее 5489.331611, min–max 5045.443666–6354.674625, σ 611.958445.

Один запуск, USD: среднее 0.008090, min–max 0.007930–0.008170, σ 0.000113.

[Журнал повторов](../../../predictions.jsonl)
