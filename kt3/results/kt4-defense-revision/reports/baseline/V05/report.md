# Диагностика сбоя агента

- Разбор `cd94803f16f64064b35058e73b495bca`
- Трейс `1f9c14cee4114d3a8697a6764537375f`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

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

[Сохранённые значения](../../../traces/V05.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `e3bbada79cf37e479b02da740d48bfca88a8d371bf2c3ee30d438b93a4fed901`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `05bc0e1fcfd61ef4b66e916b97daad5fb430558206ac9e317b864e3323302ebd`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `edd8bcdfd400534175aa995899aa985211c06ce498bf5680125a73409218fc2c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `3fbbca2ea05dd91ff9944325ebb8b0034a282c707a84fd681228a943cb7369be`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `6ffc3aecb9a9ac06fbd8827bb4965a8c294a1150df79daded3dc11b6ec99304a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `e18dba7059e4c40eca1120160ce6b4ebb3e274c06aeff1dc808f94c5922e1f73`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `55d6d3e56f7df25c3d0c00176f6a31c17b66476091e6a6c6ce54375e9fb55170`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 18.40 | 0.000000 |
| 2 | model / compose_answer / probable | 17.15 | 0.000000 |
| 3 | model / compose_answer / probable | 17.61 | 0.000000 |
| Консенсус | model / compose_answer / probable | 53.16 | 0.000000 |

Один запуск, мс: среднее 17.721264, min–max 17.146875–18.404625, σ 0.519224.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
