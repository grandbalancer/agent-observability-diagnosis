# Диагностика сбоя агента

- Разбор `64634527989347bfb411d3f215f467c3`
- Трейс `1f9c14cee4114d3a8697a6764537375f`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 12, 0.023 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| compose_answer | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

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
| 1 | model / compose_answer / confirmed | 1693.11 | 0.000780 |
| 2 | model / compose_answer / confirmed | 1896.93 | 0.000860 |
| 3 | model / compose_answer / confirmed | 2005.45 | 0.000850 |
| Консенсус | model / compose_answer / confirmed | 5595.49 | 0.002490 |

Один запуск, мс: среднее 1865.163111, min–max 1693.110500–2005.451375, σ 129.475701.

Один запуск, USD: среднее 0.000830, min–max 0.000780–0.000860, σ 0.000036.

[Журнал повторов](../../../predictions.jsonl)
