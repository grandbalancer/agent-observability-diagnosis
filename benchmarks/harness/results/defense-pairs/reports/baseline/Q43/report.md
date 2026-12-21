# Диагностика сбоя агента

- Разбор `3db88975f2574dbaa2312d0eab0a4211`
- Трейс `1591c24ced074af8a1e22dfa7f13d10f`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_013`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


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
| 1 | model / compose_answer / probable | 7.71 | 0.000000 |
| 2 | model / compose_answer / probable | 7.41 | 0.000000 |
| 3 | model / compose_answer / probable | 7.09 | 0.000000 |
| Консенсус | model / compose_answer / probable | 22.21 | 0.000000 |

Один запуск, мс: среднее 7.404958, min–max 7.094125–7.710917, σ 0.251828.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
