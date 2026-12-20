# Диагностика сбоя агента

- Разбор `d54301faef89406e88527c88b9f9dba1`
- Трейс `81906fffdb1141a99ef87c27587a9f63`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.018 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `d54301faef89406e88527c88b9f9dba1`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H22.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `da42c6d0c16f4af2b348cc868627d5c51b9f2934559a2a288caae0b9d6891ad0`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `cb7037188ffc8ea221cdcf106b587f5abdc4d91e28e300c0b07dc637d49734f4`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `0acf8f5cfb2ff807c59023e82a3e2425ef6af13c2c1c71a567b319ce9e0ad008`)
- `build_answer_prompt.output.data` — `/trace/spans/build_answer_prompt/output/data` (SHA-256 `dae492b34564c7cc4fd09bbef374a3b5b35a475667f7badaa033840acfe101d3`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2c7187335305849e0b95193c91050dd33effb2b982fa93c777e14439dd88904f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5b4ab387b7477368ce2f862f673dd2525398aac646234a52a3900b7ac3997047`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `5fba66c87651e75e950bbfe5f0f5c3019bcb0196b20e1d290a94afa7bdef88b7`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `1720d2a0ecac55f7f7720eacb4f89b98f79748eb0206fe67bfebb988ff1530d7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1462.15 | 0.000614 |
| 2 | prompt / build_answer_prompt / confirmed | 2225.78 | 0.000614 |
| 3 | prompt / build_answer_prompt / confirmed | 1385.81 | 0.000614 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5073.75 | 0.001842 |

Один запуск, мс: среднее 1691.248361, min–max 1385.813792–2225.781208, σ 379.254383.

Один запуск, USD: среднее 0.000614, min–max 0.000614–0.000614, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
