# Диагностика сбоя агента

- Разбор `1b5e5c2ae10c42fab913902c462ae3d2`
- Трейс `a6c368f0d7d34ac2818b23a86daf557d`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_071`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H24.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `9c1bed114e96b7c224bcb7ed78e00085ad3c1cf8da504cda8ba215da0ddae15b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `2962c5554f87a5bcea20425b6d348582bf322125fdd67faa0fa7da2d451f4d3d`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `4aa1a73c200d7544a605ac94f9b7a09320687f0d99083162afec76902439cbf2`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `308e5a6a7b3e52bc7880990850afe20d198b646360292c9c501cf2544c9d698b`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `01812aea91707b92cb8cf94a1d605315db6183ee12f6075543e0a063a9c05cac`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1904.73 | 0.000590 |
| 2 | tool / search_documents / probable | 2037.94 | 0.000590 |
| 3 | tool / search_documents / probable | 2029.12 | 0.000590 |
| Консенсус | tool / search_documents / probable | 5971.80 | 0.001770 |

Один запуск, мс: среднее 1990.598848, min–max 1904.732334–2037.941459, σ 60.823439.

Один запуск, USD: среднее 0.000590, min–max 0.000590–0.000590, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
