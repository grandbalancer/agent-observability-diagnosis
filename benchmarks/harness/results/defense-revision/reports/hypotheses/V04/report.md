# Диагностика сбоя агента

- Разбор `82385b7e4b0141b18829c922dd82af5b`
- Трейс `0fbfc4c1979c49d1bedf63338f8dce50`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `clarify`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V04.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `0a9bf405b9698812d41be66031784da17b2021098409c8e1a81c68aac94a09bf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `86e6bf1519cd529749213420ad6738dc5a6612d69bbef266eb2106212bc5ca27`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `43bfe21a3bb37e1b7e4a27dcb4d618e9e883e17346f5f8299c6372d716aa2eff`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `fb0e4c9549848265bb60a8b11d7acfb63bddbe709273bedd8c147072378e1219`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f5241f160afa7db13dbc86f43b888e2880ac1bf26c1c1475e27e796c0e1ab6d6`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `56ebfd5f745742653e4b687203555249f40171048c671b233c9f3da3bc22a497`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 9128.99 | 0.010866 |
| 2 | — / — / unresolved | 9584.68 | 0.011396 |
| 3 | model / parse_query / probable | 9183.61 | 0.011086 |
| Консенсус | model / parse_query / probable | 27897.28 | 0.033348 |

Один запуск, мс: среднее 9299.093348, min–max 9128.993417–9584.675292, σ 203.164243.

Один запуск, USD: среднее 0.011116, min–max 0.010866–0.011396, σ 0.000217.

[Журнал повторов](../../../predictions.jsonl)
