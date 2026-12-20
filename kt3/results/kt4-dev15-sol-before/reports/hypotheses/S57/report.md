# Диагностика сбоя агента

- Разбор `b85ea06e50514203a973139588b84afe`
- Трейс `1e98c6c08f944e2887bd4698ae65ee33`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_006`, `doc_007`, `doc_008`; фильтры `{'format': 'docx', 'source_type': 'file', 'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-19'}}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтры разбора расходятся с принятым эталоном итога. `parse_query.input.schema`, `parse_query.output.filters` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S57.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `709fc588574639cf06f85034bd4caac6f70b6917da27dc806ee079931ce8f46b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8d664d0bbd38554971337cdd2620f125a1ffd5e60c63098f0775e9ea6455ecf9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5a32e8342b7d5de95a7db0539d76140423ac8fec9471adb98d39a3058671066a`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a35e5283a7f5257de261c46ce75ce2878bfa3b83069f0df786c004a7f201bb05`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `14b11be175a7494c99bede78067323a44f7f9526f620fd4924b601c916fb8082`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `c37b44508eb459528086438bf98187f8a7b165945b0078fb2f88d061b05a8185`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `2a1458c69fc5c3f0564c58a0608a26f48177240429d93444ebda3736f4a649cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 5966.39 | 0.008724 |
| 2 | model / parse_query / probable | 4928.89 | 0.008724 |
| 3 | model / parse_query / probable | 5087.08 | 0.008724 |
| Консенсус | model / parse_query / probable | 15982.36 | 0.026172 |

Один запуск, мс: среднее 5327.451695, min–max 4928.887667–5966.387042, σ 456.388005.

Один запуск, USD: среднее 0.008724, min–max 0.008724–0.008724, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
