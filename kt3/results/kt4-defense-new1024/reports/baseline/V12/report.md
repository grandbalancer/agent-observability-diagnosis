# Диагностика сбоя агента

- Разбор `454b47a5f58f41118d9496b0c0978c1f`
- Трейс `605c681dba704c56a6674ac2a18eff39`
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

[Сохранённые значения](../../../traces/V12.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `86fa1df7cc519caa1d7a77f18c41f7f355cfda702368b5e37b8e4d162da5586a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `69c62967a67aa93e829b7f56594b947a49a3aee0d32ab9251c83a3ecde9b4008`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `559cf91cddd7b26a77397adc0fe32828255f02c5387d401a168a2e8872555f8b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `b397984470103eb0c697b6e2a2775e0e25c1872b4cbfc84d0b4a158ad19261a9`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c0da517666dfe978156a72a0e81ee19f5ce8bc846ee3fe04eb6772e65adf9510`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d665dd33526b976f8fe736f6dc8f68bf938056283f3d11d38bc64066455b68b4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4ffbee583c26d08cbba3a9827bf0277360a8be982b7d7bc5bc604a00c1197b62`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 10.26 | 0.000000 |
| 2 | — / — / unresolved | 10.50 | 0.000000 |
| 3 | — / — / unresolved | 10.62 | 0.000000 |
| Консенсус | — / — / unresolved | 31.38 | 0.000000 |

Один запуск, мс: среднее 10.459680, min–max 10.259083–10.618542, σ 0.149687.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
