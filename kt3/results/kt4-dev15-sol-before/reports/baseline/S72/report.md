# Диагностика сбоя агента

- Разбор `10a3f73ff3d3485186c658de0ba5308e`
- Трейс `0316314a88a2462c959d3bb86cf14379`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/S72.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `ea161c2166724017e5710641f6913e09b8d6fe3e48d7545e2f71d41cf408149b`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `0b6c5c687ba57904228b22222265e81b0fdb06029b415616630c97a0b5ee04e9`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `20616dfd48697aa52f4546ddd11bced215fdbb535f49ae61192ce665c02082ec`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `43eca62fa2132cca20ee4a0e1d5dd95021b2284d2fec3c641007b3c8f5ebedd8`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `06e5eaa1830480bb03b4d2694ddc0194a4db67e003ef8e4b1757816043b379fe`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `e86ce33368f4c0f9176696a40771640afa8c798c698e9d1c5084f0ee336b0846`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.97 | 0.000000 |
| 2 | — / — / unresolved | 1.15 | 0.000000 |
| 3 | — / — / unresolved | 1.07 | 0.000000 |
| Консенсус | — / — / unresolved | 4.18 | 0.000000 |

Один запуск, мс: среднее 1.394778, min–max 1.074042–1.965041, σ 0.404284.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
