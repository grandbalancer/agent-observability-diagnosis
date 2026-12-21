# Диагностика сбоя агента

- Разбор `1b35b48565fd43c1ba6fd9160768edcc`
- Трейс `efb41c52de034ebaa7f582d8ac2aed04`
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

[Сохранённые значения](../../../traces/Q40.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5e6c96b0a3f6b585933a0eb7f95c0e19029e1e72f5af30737e404b2f1233fd54`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `fb22ceee0e058b4de8add6a1684f9aaf337f9c48e83d06c200b39472993c759e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `22458c1f3a63f78c0b956b48287a3eba56256863518d5b2624c80110d7225bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `287c8ac458989a785d56930c9dc357cd2d3c2480489140f4339a45f08e38a7d6`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c518d8e726ba6fd520c61476247fa71ee08ee9df20d9c92dc6e8de388d552917`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `3bf6ad357384cfcee7dead1fe1b59812885d1aa61747680be5c6dfc685868fad`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3573d010c3181bc239f1092008a9a08c96af2a0e30076675ceef5b8d097f7413`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 15.52 | 0.000000 |
| 2 | — / — / unresolved | 14.46 | 0.000000 |
| 3 | — / — / unresolved | 14.24 | 0.000000 |
| Консенсус | — / — / unresolved | 44.22 | 0.000000 |

Один запуск, мс: среднее 14.740028, min–max 14.235125–15.522875, σ 0.561257.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
