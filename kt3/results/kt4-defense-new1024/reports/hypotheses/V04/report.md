# Диагностика сбоя агента

- Разбор `dfc8f1957b3742d592a24497fd464093`
- Трейс `eb86ce32fd264f6584f31d750f26b77c`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `no_result`.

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

[Сохранённые значения](../../../traces/V04.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `f9eb45497b038b86044170a87d57fffe4352fd053734e830a6e951e0e5ccbf80`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0a9bf405b9698812d41be66031784da17b2021098409c8e1a81c68aac94a09bf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `86e6bf1519cd529749213420ad6738dc5a6612d69bbef266eb2106212bc5ca27`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `fb0e4c9549848265bb60a8b11d7acfb63bddbe709273bedd8c147072378e1219`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f5241f160afa7db13dbc86f43b888e2880ac1bf26c1c1475e27e796c0e1ab6d6`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `56ebfd5f745742653e4b687203555249f40171048c671b233c9f3da3bc22a497`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 20331.89 | 0.016442 |
| 2 | — / — / unresolved | 4799.41 | 0.008750 |
| 3 | — / — / unresolved | 5256.01 | 0.008960 |
| Консенсус | — / — / unresolved | 30387.32 | 0.034152 |

Один запуск, мс: среднее 10129.106472, min–max 4799.414000–20331.892042, σ 7216.866623.

Один запуск, USD: среднее 0.011384, min–max 0.008750–0.016442, σ 0.003578.

[Журнал повторов](../../../predictions.jsonl)
