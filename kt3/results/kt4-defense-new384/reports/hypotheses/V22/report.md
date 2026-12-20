# Диагностика сбоя агента

- Разбор `8297d06cf9ac47c2b306949de6b800d1`
- Трейс `dd1bb8fa53184c979e56dc27e3091e48`
- Статус вероятно (`probable`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_026`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании. `doc_026` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `векторов`, `листок`, `ортогональные`, `ортонормированные`, `системы`. `search_documents.rank.output.doc_ids`, `search_documents.input.filters`, `trace.metadata.user_id`, `source:doc_026` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V22.json)

- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `0a5b41b01040e745c72362fd54073bc9801d22f2720cd67e4f55cc2e40a17c13`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `source:doc_026` из `/source_manifest/doc_026` (SHA-256 `4f62ecfcbc79f58b1f99431b87af6e3f603012d62da5afcbe0846010ba707a20`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ec2a8dd0c9b8d6f807777ac4e89ad2ad72b06b2f1bcbaed5c9f2a4b555f467`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6f60402909e7e9e7d7585a7c3f52a2bbced2afcca2d09a1e79978be039f90e5c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a672e45eb4ae5a99d67a3e2f09aebd83505113ae79c8436934c7b81abb35790e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `636ebcfa57c9898a407120c71e302d306571dfe4a2bc72bb28f348e414f824d1`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `614855d5f2cbad7eb444489192f7ea4ed179e4368355e679e8cb7ff2b679c8c8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `593e12bc22a43ed13a9b17543d401734517f5bf3b205b1db724186350fff0bb6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 4882.64 | 0.008922 |
| 2 | retrieval / search_documents.rank / probable | 5190.24 | 0.009002 |
| 3 | retrieval / search_documents.rank / probable | 6211.72 | 0.009342 |
| Консенсус | retrieval / search_documents.rank / probable | 16284.60 | 0.027266 |

Один запуск, мс: среднее 5428.198792, min–max 4882.638459–6211.717500, σ 568.085038.

Один запуск, USD: среднее 0.009089, min–max 0.008922–0.009342, σ 0.000182.

[Журнал повторов](../../../predictions.jsonl)
