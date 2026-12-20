# Диагностика сбоя агента

- Разбор `8c80c082929f42509c1ffcf89c880b7d`
- Трейс `a04ce05d04604afdb36f15b04ba72a93`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список. `doc_014` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `кажется`, `меня`, `назывался`. `source:doc_014`, `source:doc_014.query_hits`, `search_documents.input.filters`, `search_documents.rank.output.doc_ids`, `session.query`, `trace.metadata.user_id` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V51.json)

- `source:doc_014` из `/source_manifest/doc_014` (SHA-256 `38551697a34c996f1c740d66f918d1e6997773b138b831c5db0b2aac1e7b0976`)
- `source:doc_014.query_hits` из `/source_manifest/doc_014/query_hits` (SHA-256 `8b0ab2a8942fe7effca00e4388e3f18ed1a6af06ba08ea7a8e4357997187a07f`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `session.query` из `/trace/session/query` (SHA-256 `4d56f1b40e56922bf97258b3baebb2b0a7f06866d37954e209f3fd4efac3072b`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d35b52eab5c0a1a44486aa0a32ad098d316473f2e2f6254a0f976608ddc93233`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fe95d052d1b24e58f0e7630b1c273d70288d7850f9dfeb57714f26288a1cc549`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 1371.51 | 0.000720 |
| 2 | retrieval / search_documents.rank / probable | 1233.34 | 0.000570 |
| 3 | retrieval / search_documents.rank / probable | 2148.04 | 0.000720 |
| Консенсус | retrieval / search_documents.rank / probable | 4752.89 | 0.002010 |

Один запуск, мс: среднее 1584.297097, min–max 1233.342583–2148.035959, σ 402.594814.

Один запуск, USD: среднее 0.000670, min–max 0.000570–0.000720, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
