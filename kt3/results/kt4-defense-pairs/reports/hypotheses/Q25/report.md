# Диагностика сбоя агента

- Разбор `d16bb5316f80438889f659ac102a146f`
- Трейс `fd18f092b6794ca39cb85239488580db`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_081`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | не выполнялся | Нет данных |
| `search_documents` | не выполнялся | Нет данных |
| `build_answer_prompt` | не выполнялся | Нет данных |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q25.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `29ff9811343443fc15ff261b56aa3292bc97f09fd4c738dd1feb9f929215d8dd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `87e40059e26e39f17768884af22d4b1c6aea49748c48c7b8ef4fcf3a73f26584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `356b23034a8ed0e770eb3b80cf5cc34ca8fab2eb2285e8a2fd256f4c4964b8fb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `bfbdae6f28a784725f8c331cf31508ecd0e1eaf799d8604f760b332e586b9bd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 10109.30 | 0.009636 |
| 2 | model / parse_query / probable | 7626.68 | 0.010076 |
| 3 | none / — / probable | 5448.46 | 0.008972 |
| Консенсус | model / parse_query / probable | 23184.44 | 0.028684 |

Один запуск, мс: среднее 7728.147639, min–max 5448.460625–10109.299083, σ 1904.131483.

Один запуск, USD: среднее 0.009561, min–max 0.008972–0.010076, σ 0.000454.

[Журнал повторов](../../../predictions.jsonl)
