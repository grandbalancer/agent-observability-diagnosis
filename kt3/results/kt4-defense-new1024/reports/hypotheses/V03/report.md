# Диагностика сбоя агента

- Разбор `fbd908058beb4e4dbcadc4087a1b7d99`
- Трейс `4a6bc6df044a44ba9d0dcd147f4dede5`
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
| 1 | model / parse_query / probable | 5236.38 | 0.008792 |
| 2 | model / parse_query / probable | 5622.13 | 0.009152 |
| 3 | model / parse_query / probable | 6097.87 | 0.009382 |
| Консенсус | model / parse_query / probable | 16956.38 | 0.027326 |

Один запуск, мс: среднее 5652.125264, min–max 5236.378417–6097.871542, σ 352.342235.

Один запуск, USD: среднее 0.009109, min–max 0.008792–0.009382, σ 0.000243.

[Журнал повторов](../../../predictions.jsonl)
