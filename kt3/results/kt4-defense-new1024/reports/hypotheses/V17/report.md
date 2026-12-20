# Диагностика сбоя агента

- Разбор `2a903005446b4b2d88b42405b650ff0b`
- Трейс `b038102c72684e03b8ab298239dfa497`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_079`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_079` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `mass`, `measurements`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_079` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V17.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_079` из `/source_manifest/doc_079` (SHA-256 `ca6f18af8c15eaadc7afa1174fdb861e682edea57fd878d381d6b92c097494f2`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `71d56689c95f0d8fc8bece037ed1f74f946da86bcfe0dda2c36159e664a798f4`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `edc7657282344b80403df960623caea3a5d1d94d78a4692fad9de2323f1f8357`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 13722.41 | 0.013262 |
| 2 | retrieval / search_documents.rank / probable | 10502.70 | 0.011592 |
| 3 | retrieval / search_documents.rank / probable | 13586.99 | 0.013012 |
| Консенсус | retrieval / search_documents.rank / probable | 37812.09 | 0.037866 |

Один запуск, мс: среднее 12604.030208, min–max 10502.695917–13722.408000, σ 1486.895891.

Один запуск, USD: среднее 0.012622, min–max 0.011592–0.013262, σ 0.000735.

[Журнал повторов](../../../predictions.jsonl)
