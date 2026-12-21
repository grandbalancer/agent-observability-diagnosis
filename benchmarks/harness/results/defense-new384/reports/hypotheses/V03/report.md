# Диагностика сбоя агента

- Разбор `bac626fcec6e4b2081fd310e26c9de41`
- Трейс `37cb3db9993a471fb587c366dccada2a`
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

[Сохранённые значения](../../../traces/V03.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e8fa94df7fe890093658dd93312b1ebfb47819a55d50b27e88280e4a4e6b2af5`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `de6b42108bff3d0bbdb2682b0f9e919d7f1a5f5baf7a7e9c614ae1f2463f3a05`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8b5bc517b4ed2fc25ef3a529077eeb81427a5e9c6a5a838f2c7aa0a8b370f7d7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `21ec4c1477e6f6e4b4df6563d75eaa450c40fb66e6f6cbb10ebb39451e7bec96`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a87d207771108c387e82297104aefc79daa8b631ba7346084eeb844c248862c5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6c24be6b033436a6e085c6d25690fa7622a6915eb65d67d0654b0b7267e4cde8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 6147.76 | 0.009412 |
| 2 | model / parse_query / probable | 9870.78 | 0.011242 |
| 3 | — / — / unresolved | 9020.29 | 0.010682 |
| Консенсус | model / parse_query / probable | 25038.83 | 0.031336 |

Один запуск, мс: среднее 8346.276792, min–max 6147.757417–9870.779833, σ 1592.889929.

Один запуск, USD: среднее 0.010445, min–max 0.009412–0.011242, σ 0.000766.

[Журнал повторов](../../../predictions.jsonl)
