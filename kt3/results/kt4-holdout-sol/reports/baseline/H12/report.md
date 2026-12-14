# Диагностика сбоя агента

- Разбор `de747615107641d69b3234e32618c18a`
- Трейс `1c5d879e3ed6488fae50cacd3a5df274`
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

[Сохранённые значения](../../../traces/H12.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `716a67a7d69bfb5afd6a037cf5fba71af3d6bbe3b68d730cb05cc0bb26ca527b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `9d7fec72429a4033b26e16d4140f1780317d2c6094d2419ab53460f56081a40c`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `478cb18dbab2c5c5700436eaf9344d4bc34d0df763475cb556db13d0fb9b13aa`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `8cf13a960ad5816a4d38719666fa19b62a091b8613642a24009a6da03be4935a`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `10269a4ae862d2f0f215ca52f3bf8ee012b7b7803216dff4c9ea9bc4f7471ec9`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `b7791a3005bacff67b46ace155cb995ea81be67f5bcb4f22bea7a0d9db9ad796`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `1b92dd74bc58e5ef591d59b20a25c883fc38eb3c0d0ace982ceeb8e659fbb171`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.88 | 0.000000 |
| 2 | — / — / unresolved | 1.67 | 0.000000 |
| 3 | — / — / unresolved | 1.55 | 0.000000 |
| Консенсус | — / — / unresolved | 5.10 | 0.000000 |

Один запуск, мс: среднее 1.701139, min–max 1.550583–1.878292, σ 0.135102.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
