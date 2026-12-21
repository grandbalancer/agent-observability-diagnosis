# Диагностика сбоя агента

- Разбор `d96e150b9a164584af197fecb08d55ca`
- Трейс `4d08a23260a64599be3ebcd51812f96b`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_018`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_018` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `анализу`, `домрин`, `комплексному`, `лекции`, `первое`, `полугодие`, `сергеев`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_018` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.021 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_018', 'doc_043', 'doc_038', 'doc_019', 'doc_013']` (count=82).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q21.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `ddc9acdd1bfae286ec25deee59e3782587cb13b0dd952611d8246b981f4a052e`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_018` из `/source_manifest/doc_018` (SHA-256 `03c777b7fd3ea31595aead84631d4338b85443f1bc054375e45270972119cd40`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `28eec5f583688f412056076b3e9d5d4195e7f4981a102e085dfb09ba89a48659`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9c2c063151b9860ccd3bed7c8d4632a62560883be2e247f064e2f6a9c716c837`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `97816bc5adf4348af20d8792ca3f9b2aacfc8a8167be408f98df852625213b9b`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c91307989dff15bd82fd62a429148fdca12794083716f36caf3021566c796d76`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c2e662f0172f1326e4e2d939a2c8528c8a9fc47ab80ca4236823ac39f11c8e9e`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `83bb9ffa6c6879d2db82255bde1f2e364dd7d1a60bdee7cfb3b6987df268de3f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 3953.90 | 0.008570 |
| 2 | retrieval / search_documents.rank / probable | 4330.12 | 0.008790 |
| 3 | retrieval / search_documents.rank / probable | 5094.52 | 0.009110 |
| Консенсус | retrieval / search_documents.rank / probable | 13378.53 | 0.026470 |

Один запуск, мс: среднее 4459.510792, min–max 3953.896000–5094.515584, σ 474.559155.

Один запуск, USD: среднее 0.008823, min–max 0.008570–0.009110, σ 0.000222.

[Журнал повторов](../../../predictions.jsonl)
