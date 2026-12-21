# Диагностика сбоя агента

- Разбор `fb6c22e1e200429ca7fb4be9e01b89cf`
- Трейс `3d9452918d2945718121a10f60781663`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_013`.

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

[Сохранённые значения](../../../traces/S73.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `c957ac1dc74e95f81140783122595a2624ba147928ba2edd19f809c5e630a98e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `eb80f6cd74223df857d757bc35aab5ce62f24a165ab3bf3e0007604d57118cf5`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `fcd119b2c0616c913cabcd50e2035f23be31d1fc0c2948946b8660d0f025be15`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7c35a5dd703d2774f9525ca263c5b71ff7790daaeacd9e4c99eba3692ce41425`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `aeb5c20145b6e946fc010ff27ee7d2f70a0692290109297199f93a25b988cfe0`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `f70fa41534524cc13293f22aa831faf47e631f4ad95d413e9cabcbb6dfcf7838`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `632a630b45cc3262aadec68612bea1ff8839a82fb7202159fc12fc41062d11d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.90 | 0.000000 |
| 2 | — / — / unresolved | 1.59 | 0.000000 |
| 3 | — / — / unresolved | 1.57 | 0.000000 |
| Консенсус | — / — / unresolved | 5.06 | 0.000000 |

Один запуск, мс: среднее 1.688028, min–max 1.571625–1.903166, σ 0.152297.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
