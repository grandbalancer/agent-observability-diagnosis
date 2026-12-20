# Диагностика сбоя агента

- Разбор `37e316b6880b49d8b20ce779831db80f`
- Трейс `bd55de89cb4c44c2bf071a221cdaea94`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_036`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_036` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `fps`, `isaac`, `rgb`, `sim`, `медленнее`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_036` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.019 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_036', 'doc_071', 'doc_039']` (count=3).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H21.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `1cda342bd3f311205eaf02ae0e557d75cbc6d030bc93fc0efb92ba87d644469a`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_036` из `/source_manifest/doc_036` (SHA-256 `a1ffe18c651a4badfeec6886d83b5a418549335f9c12ecd4dcbc30fcd0d5d073`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d7f0dfaac5a112cf10c328eac70f0bcd91c67270c6fba694e84fabd6f48ff44f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `20b5e0a4cb4cf90f72485d07852225cc5ff22b9f0c15c2b40e344eb0419b453c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `69be2451688d9dda165897775d676ae54c1e23480e5ea9b019ec3411adfd7aea`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `5348bf3ce962dbba899f42da434084e752b95880c6e0517513a6105e117ba69f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `205cf62e4b725cccd3350437feeae8b20295483614dd74af717951aeafe97d85`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `41771a96bfd38599ed97ec3bc838580a519a2e619964bff5217f791e727310f7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4747.28 | 0.008674 |
| 2 | retrieval / search_documents.rank / probable | 6050.62 | 0.009164 |
| 3 | retrieval / search_documents.rank / probable | 4452.06 | 0.008534 |
| Консенсус | retrieval / search_documents.rank / probable | 15249.96 | 0.026372 |

Один запуск, мс: среднее 5083.318556, min–max 4452.062041–6050.616959, σ 694.520252.

Один запуск, USD: среднее 0.008791, min–max 0.008534–0.009164, σ 0.000270.

[Журнал повторов](../../../predictions.jsonl)
