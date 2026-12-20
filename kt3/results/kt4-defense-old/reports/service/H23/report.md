# Диагностика сбоя агента

- Разбор `4a817daff8104d0b9919049fbe5fa1ce`
- Трейс `484e2b68f4424f6c85d714bc21ea2add`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Влияние на ответ не проверено. Нужен воспроизводимый пример замены.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | В поиск ушло одно новое слово. Вне выдачи есть файлы с редкими словами исходного запроса. `doc_034` в источнике есть, в индексе есть, в выдаче ранжирования нет. Слова после нормализации `между`, `превращаются`. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `source:doc_034`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output`, `trace.metadata.user_id` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 0 из 12, 0.000 с, 0.00000 USD.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H23.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `7979ccb952e7aab54748d277c11c646c960009594e3d1ef2b29f1dc2930629e7`)
- `parse_query.output.search_text` из `/trace/spans/parse_query/output/search_text` (SHA-256 `f32af962aa06e4f20ceda568d6493687257ce3aff79853b582d13ee6fbf5171b`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `86fa1df7cc519caa1d7a77f18c41f7f355cfda702368b5e37b8e4d162da5586a`)
- `source:doc_034` из `/source_manifest/doc_034` (SHA-256 `27e772c08e6d49b1adb99f5865e5322cee21bcf03862831ecd6bd2d4b7c392b8`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `ff4734af9c26a45e810742631e3763848204cb794827ce5ef127fc42dec2eece`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `559cf91cddd7b26a77397adc0fe32828255f02c5387d401a168a2e8872555f8b`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `42c2971ae9033924ba638096e5b2d72032ae365dd77cd9bcbc51569def29ee68`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c0da517666dfe978156a72a0e81ee19f5ce8bc846ee3fe04eb6772e65adf9510`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff4734af9c26a45e810742631e3763848204cb794827ce5ef127fc42dec2eece`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b397984470103eb0c697b6e2a2775e0e25c1872b4cbfc84d0b4a158ad19261a9`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d665dd33526b976f8fe736f6dc8f68bf938056283f3d11d38bc64066455b68b4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4ffbee583c26d08cbba3a9827bf0277360a8be982b7d7bc5bc604a00c1197b62`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1999.96 | 0.000796 |
| 2 | model / parse_query / probable | 2022.92 | 0.000736 |
| 3 | model / parse_query / probable | 2032.77 | 0.000796 |
| Консенсус | model / parse_query / probable | 6055.65 | 0.002328 |

Один запуск, мс: среднее 2018.550931, min–max 1999.959375–2032.771417, σ 13.747417.

Один запуск, USD: среднее 0.000776, min–max 0.000736–0.000796, σ 0.000028.

[Журнал повторов](../../../predictions.jsonl)
