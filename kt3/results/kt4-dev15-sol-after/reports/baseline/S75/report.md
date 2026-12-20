# Диагностика сбоя агента

- Разбор `88bad11bc8194bc29e8816cbeb0b4f2f`
- Трейс `87b9a1f4a45c494181930fa10639427e`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — явные ограничения запроса; фильтры `{'format': 'docx'}`.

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

[Сохранённые значения](../../../traces/S75.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `25c6daac563b88cc583b862826da0cdaa2363c72aebfc24780a09d53882570ed`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d6998910c3b0888fd6c384b346f8c7245cdc90f6e00197c78a20c6f6ec8c3b5a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `7bc72ba497e1a7520ce81d0bc06dc935fa53a077e6705a42d9f5c229bf993bba`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fcb1d7d94ae115c12374ec5acf2fa2e406ab6d4510993d3ee7a0c581d37ae61f`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `a27643be33a5f5fde614179d41effa8e3de10dfab487a1f219c7c55817771111`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `3284f3be14f8da69ddc98c05df3cc634d561987d3c7bd9af78f41430f168a208`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `987ffd4a4ca933e2fd21169e5c4fb3618bf7cb1582d5d25dbc40d1c421186cf3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 0.93 | 0.000000 |
| 2 | — / — / unresolved | 0.49 | 0.000000 |
| 3 | — / — / unresolved | 0.50 | 0.000000 |
| Консенсус | — / — / unresolved | 1.92 | 0.000000 |

Один запуск, мс: среднее 0.640028, min–max 0.485875–0.934333, σ 0.208184.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
