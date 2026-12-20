# Диагностика сбоя агента

- Разбор `3c9f46d8bf83452abe02b0a298343b81`
- Трейс `59acdf0fa4ec422b98326ed1d8b71237`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H06.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `2a761781e21fbe884e4d34d0f889b72599149ca00e6d86f96eefee18c446bd19`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `08ca6a0340a9e090a05712f4e8e9ba42f684e2fe0263e71f9b3532daaf01393f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `9e986f2b727255a1d8355fb7528d00e298118cb12ed1c65e33887ea79fa3168a`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `c3881d0b7245d91baf168f37fb74a5fd1f4971d15dfa9a5251438e8c32e67bbf`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `cd1b0c69655aab57b2661cd6384f8e8cbadbf4efc752fee5fafd4df5db4806ad`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `85696f433ee5779983baea30c3f9c6e3dc7525e280f1fde5dd94a8555ceadd8b`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `93f4a68b091d8234844189d92e3a7c44c337322fccc7b4c801415ead5ba8c93d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.68 | 0.000000 |
| 2 | — / — / unresolved | 1.60 | 0.000000 |
| 3 | — / — / unresolved | 1.40 | 0.000000 |
| Консенсус | — / — / unresolved | 4.68 | 0.000000 |

Один запуск, мс: среднее 1.560431, min–max 1.397917–1.678750, σ 0.118832.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
