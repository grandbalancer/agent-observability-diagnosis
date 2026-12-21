# Диагностика сбоя агента

- Разбор `7cd3b4a66a5d4baca30b179a2117bb45`
- Трейс `484e2b68f4424f6c85d714bc21ea2add`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H23.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `86fa1df7cc519caa1d7a77f18c41f7f355cfda702368b5e37b8e4d162da5586a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff4734af9c26a45e810742631e3763848204cb794827ce5ef127fc42dec2eece`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `559cf91cddd7b26a77397adc0fe32828255f02c5387d401a168a2e8872555f8b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b397984470103eb0c697b6e2a2775e0e25c1872b4cbfc84d0b4a158ad19261a9`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c0da517666dfe978156a72a0e81ee19f5ce8bc846ee3fe04eb6772e65adf9510`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d665dd33526b976f8fe736f6dc8f68bf938056283f3d11d38bc64066455b68b4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4ffbee583c26d08cbba3a9827bf0277360a8be982b7d7bc5bc604a00c1197b62`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 37.71 | 0.000000 |
| 2 | — / — / unresolved | 36.94 | 0.000000 |
| 3 | — / — / unresolved | 37.63 | 0.000000 |
| Консенсус | — / — / unresolved | 112.29 | 0.000000 |

Один запуск, мс: среднее 37.429264, min–max 36.942459–37.712792, σ 0.345779.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
