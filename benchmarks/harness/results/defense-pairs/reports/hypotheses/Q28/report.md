# Диагностика сбоя агента

- Разбор `c27c566f42ce46469fee5e469afbcf87`
- Трейс `dfe339d198534e1e95e9568b6b75492c`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q28.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `96f8ab9a3a88f41cc98d8ea3256373d10f41325c68771aafef6f406dcef2155a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5f80120df122b07b0e0cf0d91cf5765098fd7ef9c8cebb746c110de446fd7167`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3c8021dc9ac50991db5bffff946d924ec73f65266ba1229883a89aa895046988`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0d3c89e13b175122fe22a6761d88c78f603d66865be99e40e93362f2e90a3e72`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c651bc716b0cf38783abcb2959c24b19bc94f18c6cfc23b32c5f9ef0642c44ff`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d209d2328a90e8d692f9f40dab3f987a53b9289433d8a83e5dd1e66eacde15b2`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ddcb3a7b70c7de218ccdfa16bdaf48e5384bda8cd6cedd3626b70264e3e66fa8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3244.59 | 0.008304 |
| 2 | — / — / unresolved | 3522.16 | 0.008384 |
| 3 | — / — / unresolved | 3637.14 | 0.008464 |
| Консенсус | — / — / unresolved | 10403.89 | 0.025152 |

Один запуск, мс: среднее 3467.964153, min–max 3244.593834–3637.139916, σ 164.774379.

Один запуск, USD: среднее 0.008384, min–max 0.008304–0.008464, σ 0.000065.

[Журнал повторов](../../../predictions.jsonl)
