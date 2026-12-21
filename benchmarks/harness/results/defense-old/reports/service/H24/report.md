# Диагностика сбоя агента

- Разбор `fe9016983bc3488d804d57edb1e7cdcd`
- Трейс `f23f36f9db3e497f8055d8dcca91f9e5`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_071`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.016 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H24.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `9c1bed114e96b7c224bcb7ed78e00085ad3c1cf8da504cda8ba215da0ddae15b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `2962c5554f87a5bcea20425b6d348582bf322125fdd67faa0fa7da2d451f4d3d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4aa1a73c200d7544a605ac94f9b7a09320687f0d99083162afec76902439cbf2`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `308e5a6a7b3e52bc7880990850afe20d198b646360292c9c501cf2544c9d698b`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `01812aea91707b92cb8cf94a1d605315db6183ee12f6075543e0a063a9c05cac`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1754.00 | 0.000760 |
| 2 | tool / search_documents / confirmed | 1670.07 | 0.000710 |
| 3 | tool / search_documents / confirmed | 1585.94 | 0.000560 |
| Консенсус | tool / search_documents / confirmed | 5010.00 | 0.002030 |

Один запуск, мс: среднее 1670.000319, min–max 1585.938542–1753.997208, σ 68.609678.

Один запуск, USD: среднее 0.000677, min–max 0.000560–0.000760, σ 0.000085.

[Журнал повторов](../../../predictions.jsonl)
