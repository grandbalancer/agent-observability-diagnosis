# Диагностика сбоя агента

- Разбор `aad172543aea49b99ab630733e28b7bd`
- Трейс `83da87fe6d0c4485ba7fd2ba6ab4c8a7`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — явные ограничения запроса.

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

[Сохранённые значения](../../../traces/S26.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `3b19977f3c738d95d80b5bcdf05f4a530c47a389829f7222e00f4bd3e5eec2da`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `890d402c7bc702034dd8585d99148ff27fa9f4e0748e94d197b8dfe9e53dbbc6`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0b3553d7acd671827bf30149aef7c0a5c026bcb20f075cd8f13a4585c853d3a0`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `686591e6b6319c884f7489dafe60cd3080058d1f5bcd3302fe498361f4ce2930`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `0b42b7b65d7b51da3e1561387be9da202964fb91a3a300e93923770bbf967da1`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `0c74010c56f9da6aeb4b44525075c7f241c4433cfc4b8d469afbcb8b8ca229b5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `0289d9fef7bd661df1fa0d2107c3c1aeb62596e9e059f521d13ed3659f779906`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.65 | 0.000000 |
| 2 | — / — / unresolved | 0.56 | 0.000000 |
| 3 | — / — / unresolved | 0.62 | 0.000000 |
| Консенсус | — / — / unresolved | 1.83 | 0.000000 |

Один запуск, мс: среднее 0.609833, min–max 0.556583–0.653750, σ 0.040213.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
