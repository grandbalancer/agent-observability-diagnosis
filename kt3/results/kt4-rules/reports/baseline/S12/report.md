# Диагностика сбоя агента

- Разбор `29dadbb5e51b4004a7b8c56c4b3c78b3`
- Трейс `a9c8664741724cb3aa410fa01125be32`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — явные ограничения запроса; фильтры `{'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-25'}}`.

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

[Сохранённые значения](../../../traces/S12.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4550ab28c8a877004eb4c4182b7c355ce9c3de6700f97fbb6f3940730f3d34d2`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `4b5a15630924e82400131543d141a845128b2a3693b2350f17a6d893f4f44b27`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `f0386890d78666d255a90f3445be8ac666bd8c3ea789da479c8c90cfd0a7d888`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `6ee8dbeeeb4d1d9f09be797a24bc0a6b8a63af927e759ca686dacf0ac0da0987`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `41330a9a537365cf786492c98ddb17a2a7d37b187c4bf93eed4b5d45b4287b7d`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `ba85659079608293aa7c5c945282b8d78bd4c32e2ea21bbce1805f842825ce17`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ab442cfbfc3f6684ea394aed06876ae169c7779c36516fca80de7f36bade78fb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.01 | 0.000000 |
| 2 | — / — / unresolved | 0.97 | 0.000000 |
| 3 | — / — / unresolved | 0.89 | 0.000000 |
| Консенсус | — / — / unresolved | 2.87 | 0.000000 |

Один запуск, мс: среднее 0.957028, min–max 0.888875–1.012667, σ 0.051307.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
