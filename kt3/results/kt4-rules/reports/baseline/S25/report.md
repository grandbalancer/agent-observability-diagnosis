# Диагностика сбоя агента

- Разбор `db6aa2208377488db46942a1abdda8f2`
- Трейс `20b2a3739dc14d629fa27afce92b8309`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_059`.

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

[Сохранённые значения](../../../traces/S25.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `00dae4b1b04339cc72decab630d9b0ec32d3eb805bdc1d4f55522d8cb1b1bc12`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `a45cb2c754379941a510c649f36b03de25623aa4e393b4652bd4603325c9ce49`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `dac20ec185d019363ec11ae7c7c9a984a559059e140809d54cf7176cfc3fb37b`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `76abf48d6e9fa53397696498dc38c5d3ccd9594e4138a81b6c497ec81cb07b05`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `3cd1ed1fc4b4c3d0b06d2c1507525d8efbea6f272f01e364255dcefa7e98a42d`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `25c38885df53fabdfb3594976cf8d480b346094e56abd5104407ce088d000ddf`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `6df2c8c8ef6d51f83560f3131f133c715ed3ea31a942350cb926b45443b5b323`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.33 | 0.000000 |
| 2 | — / — / unresolved | 1.39 | 0.000000 |
| 3 | — / — / unresolved | 1.43 | 0.000000 |
| Консенсус | — / — / unresolved | 4.14 | 0.000000 |

Один запуск, мс: среднее 1.381153, min–max 1.326375–1.429375, σ 0.042304.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
