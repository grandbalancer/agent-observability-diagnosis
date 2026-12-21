# Диагностика сбоя агента

- Разбор `3f18c4b63d8a49c38f091b7dcf4eca73`
- Трейс `e6615cc3d896467380cdaa8e4ea8a945`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы имя файла в запросе и каталог пользователя, действие `no_result`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.016 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q43.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c7fc6e16bbbd1c715c138efed0917d75d21beca87798027fb7af308628733e38`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `102fda03f7ab94c956afc8a210cb93aa208d4008fe074460f9139dd362c0a285`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e8e24164dbca1f76f20a1e2b730e823df4eecde9272e1264ca46ecaa40838e06`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `c1736a2fd264582e033ad5072b3ad6e21b107e261c31c710cfc34f6dfa52a16b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / confirmed | 1856.22 | 0.000838 |
| 2 | model / compose_answer / confirmed | 1871.11 | 0.000868 |
| 3 | model / compose_answer / confirmed | 1917.60 | 0.000848 |
| Консенсус | model / compose_answer / confirmed | 5644.93 | 0.002554 |

Один запуск, мс: среднее 1881.643014, min–max 1856.219584–1917.598166, σ 26.140906.

Один запуск, USD: среднее 0.000851, min–max 0.000838–0.000868, σ 0.000012.

[Журнал повторов](../../../predictions.jsonl)
