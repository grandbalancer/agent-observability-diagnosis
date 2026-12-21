# Диагностика сбоя агента

- Разбор `6ed6188b32a5465d8cf764cee1b615b9`
- Трейс `0fbfc4c1979c49d1bedf63338f8dce50`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_072`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_072` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `запись`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_072` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.026 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_072', 'doc_013']` (count=2).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V04.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `5e630e485f7ee95797603866a8f0dd13383aa87f07832aec84c5939712d662ea`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_072` из `/source_manifest/doc_072` (SHA-256 `fc8babd349423e0e986567a71baca8c081b300ce3a069c2773d73c8a98409ddd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0a9bf405b9698812d41be66031784da17b2021098409c8e1a81c68aac94a09bf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `86e6bf1519cd529749213420ad6738dc5a6612d69bbef266eb2106212bc5ca27`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `fb0e4c9549848265bb60a8b11d7acfb63bddbe709273bedd8c147072378e1219`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f5241f160afa7db13dbc86f43b888e2880ac1bf26c1c1475e27e796c0e1ab6d6`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `56ebfd5f745742653e4b687203555249f40171048c671b233c9f3da3bc22a497`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 12323.15 | 0.012696 |
| 2 | retrieval / search_documents.rank / probable | 11351.30 | 0.012088 |
| 3 | retrieval / search_documents.rank / probable | 7718.41 | 0.010478 |
| Консенсус | retrieval / search_documents.rank / probable | 31392.86 | 0.035262 |

Один запуск, мс: среднее 10464.287181, min–max 7718.406459–12323.151541, σ 1981.753068.

Один запуск, USD: среднее 0.011754, min–max 0.010478–0.012696, σ 0.000936.

[Журнал повторов](../../../predictions.jsonl)
