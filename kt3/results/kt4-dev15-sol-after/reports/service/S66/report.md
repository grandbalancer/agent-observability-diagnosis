# Диагностика сбоя агента

- Разбор `a7e756a325a147d1b6752873d1a58d48`
- Трейс `fee18f4289f1427786fbced4c920cdd0`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_076`; фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.006 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Эталон разбора по явным ограничениям запроса: `{'source_type': 'url'}`, порядок `relevance`.

Точные подстановки — в журнале, analysis_id `a7e756a325a147d1b6752873d1a58d48`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S66.json)

- `parse_query.input.query` — `/trace/spans/parse_query/input/query` (SHA-256 `c9094f8ab2aa71520b22d6e7c3854d022369624721af6d98aae0f19e7399e7f6`)
- `parse_query.output.search_text` — `/trace/spans/parse_query/output/search_text` (SHA-256 `d3d0fb09e07f84f66ec40438c946824bff9e4fdf33c84e6933306ccfcfacd6fe`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` — `/trace/spans/parse_query/input` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5650f78173f51c7e3eba550ccdeaac33df30bf364dc2099fd70672d4cf26117c`)
- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `95f5e9215bf823bc4a101465b5bedb83f553c9a113deb31dafd6a2085a319cb3`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 1471.75 | 0.000586 |
| 2 | model / parse_query / confirmed | 1538.54 | 0.000586 |
| 3 | model / parse_query / confirmed | 1478.07 | 0.000586 |
| Консенсус | model / parse_query / confirmed | 4488.36 | 0.001758 |

Один запуск, мс: среднее 1496.120195, min–max 1471.752167–1538.539417, σ 30.105574.

Один запуск, USD: среднее 0.000586, min–max 0.000586–0.000586, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
