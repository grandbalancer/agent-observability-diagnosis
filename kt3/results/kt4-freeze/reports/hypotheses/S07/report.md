# Диагностика сбоя агента

- Разбор `eaaf781af8f748ff9d46bb5c86926216`
- Трейс `22446fd5830b49c19d9f2418f10671e7`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'uploaded_at': {'gte': '2026-10-18', 'lt': '2026-10-25'}}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S07.json)

- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `cfef7f30cd6e73d5720b9f83f58949fd925da3accd2ab50064424bde2812ae8f`)
- `trace.metadata.now` — `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` — `/trace/session/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `31dc19e8651194bd0f025724c174d27e178e935bc281dafc78f322f5369c3238`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `c7839f85fddba967ffb9ed26cccb5edead1ccd40abe00ca384f5a8e0479e5e36`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `d566c9ceab643a4c779b8c1feb5377814af436ec5f843c1d12073f541b8e6fde`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `7ee3507d09600a72605c9cc559613dbeda054584915ad57f6915272c900217c5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `03e3a22f491b849f866688a4bf5d4476a4adb8a4150b84c96de5df09c88bff9e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1351.10 | 0.000602 |
| 2 | prompt / build_parse_prompt / probable | 1693.69 | 0.000602 |
| 3 | prompt / build_parse_prompt / probable | 1762.27 | 0.000602 |
| Консенсус | prompt / build_parse_prompt / probable | 4807.07 | 0.001806 |

Один запуск, мс: среднее 1602.355611, min–max 1351.103250–1762.273125, σ 179.854955.

Один запуск, USD: среднее 0.000602, min–max 0.000602–0.000602, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
