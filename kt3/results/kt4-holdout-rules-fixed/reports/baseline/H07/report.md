# Диагностика сбоя агента

- Разбор `603b7b6f63204452be6ef87d1ec8eb57`
- Трейс `3cc2f5beabc9415686c8171397b4eae6`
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

[Сохранённые значения](../../../traces/H07.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `33ec9b61043aaa48500c9b4e92468ec7d3076f910966f0c378e33eecfd5961d8`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cc65e4dcb6e9f34abd5d7108052190626fcf578106f64c9e6d58217efb92d908`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `e9c13489bffa1df53f8b4b178c1d5240f912abaf8ce35d8f7d810bb041b1db9b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7304a31d4ed218e4585704a70b859062a88ce94b241b6a16ef69bec5a3652b64`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `508ac82c7f3c9e87295189cc944dd84155d6ba6b3f3d3971902ee25567482226`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `dce0a088d513d6ad32ac5d1d1ddefad6ba4932e67a17df11e7e627a7df20c4a4`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.28 | 0.000000 |
| 2 | — / — / unresolved | 1.18 | 0.000000 |
| 3 | — / — / unresolved | 1.17 | 0.000000 |
| Консенсус | — / — / unresolved | 3.63 | 0.000000 |

Один запуск, мс: среднее 1.209958, min–max 1.167291–1.279625, σ 0.049675.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
