# Диагностика сбоя агента

- Разбор `79d1ebd029264f3c9853abb64884e819`
- Трейс `46ebce65f682433684f4206c9e049727`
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

[Сохранённые значения](../../../traces/S03.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `9047afaa9b5ea229c29103bf2805cd82d7b191fdcad65d0e7a246cb3cf7d36ae`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a7f63060ee5104c247cff39176bce104ccf82ff0b87e273b43f51e83f1cae9bc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3c962ea3a85e3837e71d5dc031968405c31d566c879680f3081c9aef6628bdad`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ea49e150a58d049d45619ab2c5d72c0730586447d0685645b83d0cfbc88d7f27`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `7f077aadaecaf2c623ee2ad5b090e570a7e71ce1c487ebf2c167af92df101e93`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `e60a71b4875fcd0e2298fdacf6321607a73f4475d9019a298d77ccaa9484e9c0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `55cff198696478083f661ca1897d22d6a13b69b0f4e441583f8cd3fcb7b42422`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.42 | 0.000000 |
| 2 | — / — / unresolved | 4.74 | 0.000000 |
| 3 | — / — / unresolved | 4.14 | 0.000000 |
| Консенсус | — / — / unresolved | 13.29 | 0.000000 |

Один запуск, мс: среднее 4.431056, min–max 4.135542–4.741542, σ 0.247625.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
