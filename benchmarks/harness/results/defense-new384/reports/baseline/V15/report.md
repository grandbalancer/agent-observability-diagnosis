# Диагностика сбоя агента

- Разбор `3c7f3400e8d644bb88afcf75aab3e297`
- Трейс `8729153f65b546fd8ae760850185464b`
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

[Сохранённые значения](../../../traces/V15.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `3cd5105c0e5c09407a302101f4f6d5feb24daa813afd7f64f7df3c32b94893df`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `185508bb1c1a08b8cfb424f0758f2eaf984c58a9f2fda0cf398fd7454e5ee825`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `41bad64331340ebb778793799d9f6d54d835fc892e8bf0d289b5e749ee92755e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ea49e150a58d049d45619ab2c5d72c0730586447d0685645b83d0cfbc88d7f27`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f9f8609dbad5c6773e39368063bc4f97574cbbb4d82b58bb5e4b971dacb3917b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cca8c73c07adc374777af08d71fd24cb2cc297ee7ae70332fcae2b6a11d8fbe0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `01ec57517f448bd6bf04092739480141440e0a7bca84d8e74ddb4507e83e4c83`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.53 | 0.000000 |
| 2 | — / — / unresolved | 4.08 | 0.000000 |
| 3 | — / — / unresolved | 4.21 | 0.000000 |
| Консенсус | — / — / unresolved | 12.82 | 0.000000 |

Один запуск, мс: среднее 4.272708, min–max 4.079875–4.530542, σ 0.189638.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
