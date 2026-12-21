# Диагностика сбоя агента

- Разбор `81ecbb38e0e04584987fa2992076585b`
- Трейс `9aaef4f1ea4d46209574027498de1193`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_075`.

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

[Сохранённые значения](../../../traces/H14.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `a70cc69c4f61d6aa2c7ddd2f882d6bdba6cd5fc0fa0a2ba20017c26fca0e5bc5`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `9f4b9e12798d4c8fbc95e09d8226103af4acbde300942bca1fd029a75201b0d9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `43358d1c911a4995ec060ee543ccd22cda49c8080761b3f3893c921f551e28a7`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `085515f0233e2ba0ec3384c4b35b5fbb8c82996471a997a3821f0f5c68ed58fe`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `cf734662d8a0efa6bc3a813bd857903f431a4148609d71bfa45924b41fd2f624`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e99e291457a84f06d3f01fefad0035592862e33252fd3b8f7f7c405c37a9ea9d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 1.10 | 0.000000 |
| 2 | none / — / probable | 1.09 | 0.000000 |
| 3 | none / — / probable | 0.99 | 0.000000 |
| Консенсус | none / — / probable | 3.18 | 0.000000 |

Один запуск, мс: среднее 1.061153, min–max 0.994709–1.096792, σ 0.047024.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
