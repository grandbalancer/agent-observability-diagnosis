# Диагностика сбоя агента

- Разбор `ab8f414184554c4e9b39036bc242e910`
- Трейс `bfa6926d617e458c98bd7737808cdd75`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_008`.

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

[Сохранённые значения](../../../traces/S08.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `87648c724b736093c80efa652a9ae0a0bb3c566b763edcb5807d3bf33c2ed8d7`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `8afc1e6269139b2749a344cd9dc0508653317ad1643023207553a18585d38b47`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `cf8d4246626c812fb0da15d5dfd56ae5cda2652bcfa056ce235486e528c21ae2`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `373fe1eb70b323db85e0d492dea1e4f5ab4083d3bb73e8bc6a9c0458c143c9c1`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `155c7e12dbd284f13f0dcfc48bb35a110cf6acc66f8f13286c900c9e100abc84`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d0805d6d7a0962a7bc84806ed296071161b07a526db73b25474e9bd28bfd5473`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `9adab39937f2411fed0e4283aee6b56e4f5b9e1c96ec1c1c039d9f78abad593e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.34 | 0.000000 |
| 2 | — / — / unresolved | 1.18 | 0.000000 |
| 3 | — / — / unresolved | 1.22 | 0.000000 |
| Консенсус | — / — / unresolved | 3.73 | 0.000000 |

Один запуск, мс: среднее 1.244945, min–max 1.176167–1.335958, σ 0.067102.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
