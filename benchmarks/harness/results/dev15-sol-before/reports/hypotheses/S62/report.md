# Диагностика сбоя агента

- Разбор `236979e31f3245c9901f7467a2c91130`
- Трейс `53b22431c4c94884a03d48de3d1049d5`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_006`; фильтры `{'filename': 'change.docx'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Фильтры разбора расходятся с принятым эталоном итога. `parse_query.input.schema`, `parse_query.output.filters` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S62.json)

- `parse_query.input.schema` — `/trace/spans/parse_query/input/schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `parse_query.output.filters` — `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `c9ddb698590f405788bdfc91153d778d48be7529b63d64b15f1b6005e4de6638`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `3d4f7b5861766c1ed9d6e600d5471729cf77555481d7d9682e38b167c9807fa8`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `02d56dac7466939ac1d35aa0d9be77c5a85820b1a0411f3b66a5a3ab7c048c4e`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `20208fee563e39d9ad9bfa1b1d5afded531c3e7a368dadf5c791eecbffae6117`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `532b491a8ea4cd5b6947d9b0567bbfdf59156de68d77d85783abbb61a01ba6e0`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `b746f376566c17459f54c0b8a38e7406186774112497552d3d974cd6ae2866a6`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 6948.93 | 0.008204 |
| 2 | model / parse_query / probable | 13400.51 | 0.008124 |
| 3 | model / parse_query / probable | 5167.47 | 0.008034 |
| Консенсус | model / parse_query / probable | 25516.91 | 0.024362 |

Один запуск, мс: среднее 8505.637445, min–max 5167.469709–13400.510750, σ 3536.782000.

Один запуск, USD: среднее 0.008121, min–max 0.008034–0.008204, σ 0.000069.

[Журнал повторов](../../../predictions.jsonl)
