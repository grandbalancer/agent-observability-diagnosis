# Диагностика сбоя агента

- Разбор `df4323903ae04f80b54c997263663d50`
- Трейс `197473c39efc44fc8ca61f801d24d2cc`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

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

[Сохранённые значения](../../../traces/H21.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `b8854532a89df33a40474a30aa0fc64929a4ab9437e760a672ffe81ee4912c1e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `d7f0dfaac5a112cf10c328eac70f0bcd91c67270c6fba694e84fabd6f48ff44f`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `20b5e0a4cb4cf90f72485d07852225cc5ff22b9f0c15c2b40e344eb0419b453c`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `69be2451688d9dda165897775d676ae54c1e23480e5ea9b019ec3411adfd7aea`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `5348bf3ce962dbba899f42da434084e752b95880c6e0517513a6105e117ba69f`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `205cf62e4b725cccd3350437feeae8b20295483614dd74af717951aeafe97d85`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `41771a96bfd38599ed97ec3bc838580a519a2e619964bff5217f791e727310f7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 1.25 | 0.000000 |
| 2 | — / — / unresolved | 1.23 | 0.000000 |
| 3 | — / — / unresolved | 1.24 | 0.000000 |
| Консенсус | — / — / unresolved | 3.72 | 0.000000 |

Один запуск, мс: среднее 1.238625, min–max 1.225667–1.253250, σ 0.011322.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
