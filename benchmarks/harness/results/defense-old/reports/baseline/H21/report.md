# Диагностика сбоя агента

- Разбор `d9ca48a7e2ef4d86a615984bec147131`
- Трейс `bd55de89cb4c44c2bf071a221cdaea94`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H21.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b8854532a89df33a40474a30aa0fc64929a4ab9437e760a672ffe81ee4912c1e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d7f0dfaac5a112cf10c328eac70f0bcd91c67270c6fba694e84fabd6f48ff44f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `20b5e0a4cb4cf90f72485d07852225cc5ff22b9f0c15c2b40e344eb0419b453c`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `69be2451688d9dda165897775d676ae54c1e23480e5ea9b019ec3411adfd7aea`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `5348bf3ce962dbba899f42da434084e752b95880c6e0517513a6105e117ba69f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `205cf62e4b725cccd3350437feeae8b20295483614dd74af717951aeafe97d85`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `41771a96bfd38599ed97ec3bc838580a519a2e619964bff5217f791e727310f7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 4.50 | 0.000000 |
| 2 | — / — / unresolved | 3.93 | 0.000000 |
| 3 | — / — / unresolved | 4.19 | 0.000000 |
| Консенсус | — / — / unresolved | 12.61 | 0.000000 |

Один запуск, мс: среднее 4.204695, min–max 3.929584–4.498125, σ 0.232467.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
