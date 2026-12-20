# Диагностика сбоя агента

- Разбор `0e1ae09881db4fe5afb6ca1f46e45675`
- Трейс `91f36df20b734b0f93823390d787eaf8`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V48.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `6c981ff1db0ee2a0361cac8a0d66e52c62483caa18a5c3fd4c4673123178b3d1`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b218b74102fa84ef2bc57887ae30415c30b2054f2a927c2c6525fa9296ba5615`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `12aaa9bdb2f03dde3cc9c11f19f4fb7b56a59ef12edb7721bbcc5ed821b90ee9`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f579026fdc3674a392150aa23ceff5069909a793e51b0ea4456acf6e098910c6`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `660facf24669f78ee9c6e71ebda764bb05aadd6012be8e2c734b84c7e68dc26a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9ecab842ae95795df1bad8b3de4d9dd5e785cf0eab36937d8c9564b7b6089c06`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `4321a7029a78fe1d37ca88f91a2001512fd44fe21feb0715abf01b28981c2749`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4f2abf58b117190e1197810c565fc1d44c78b55f71f2c6a9390db9507af3fadd`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 2291.83 | 0.000910 |
| 2 | prompt / build_answer_prompt / probable | 1312.59 | 0.000570 |
| 3 | prompt / build_answer_prompt / probable | 1580.43 | 0.000570 |
| Консенсус | prompt / build_answer_prompt / probable | 5184.85 | 0.002050 |

Один запуск, мс: среднее 1728.284070, min–max 1312.591709–2291.829667, σ 413.216795.

Один запуск, USD: среднее 0.000683, min–max 0.000570–0.000910, σ 0.000160.

[Журнал повторов](../../../predictions.jsonl)
