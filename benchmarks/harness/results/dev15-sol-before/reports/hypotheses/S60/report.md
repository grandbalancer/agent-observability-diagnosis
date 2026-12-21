# Диагностика сбоя агента

- Разбор `5181a180b8764871a85e253ff719e3b0`
- Трейс `fd6f2949992c45de8d2bcc0f3c9121b4`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

Нарушений контракта по шагам не найдено, но полного эталона итога нет: жалоба не называет проверяемый документ, а модель не подключена или её предложение не прошло проверку. Вывод «сбой не найден» без эталона не делается.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_074`.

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

[Сохранённые значения](../../../traces/S60.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `bb08ef4593206cb88d3efab6295ec3b4152828c3e5d859a74ecdc3cdb5b919e5`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `01e109c6a4d3e8456c2947e64242f664ad699d2556693bf85a311d4c44c6703a`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `05d80ea3b459562a95ffe155b0eeb8981cbaffd922fe4469c787d3d9388d019e`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7ee01d6a1c3f2510a7ea58b33ff0c38ff96cde18ef4d1061ce8f6e6f75412d70`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `234d9208cafb179f691532c31a0fcab28cab1b6459963083906f62e8230972d2`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `d1f4c0612a5b5f890a1fa000048e5485f4e16f92863719856c05192846b7d1a8`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `f32317fd7fffdc0607f599034c8f8c2696c631850e10ce4ae266b19c59f306e2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 2107.66 | 0.007276 |
| 2 | — / — / unresolved | 2308.54 | 0.007276 |
| 3 | — / — / unresolved | 2855.55 | 0.007506 |
| Консенсус | — / — / unresolved | 7271.76 | 0.022058 |

Один запуск, мс: среднее 2423.918556, min–max 2107.662500–2855.554583, σ 316.038020.

Один запуск, USD: среднее 0.007353, min–max 0.007276–0.007506, σ 0.000108.

[Журнал повторов](../../../predictions.jsonl)
