# Диагностика сбоя агента

- Разбор `81b19d2312904bd98ba9904ef945b3bb`
- Трейс `7469240ebd7f408eb0df482c8e0a8f96`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_059`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S25.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `00dae4b1b04339cc72decab630d9b0ec32d3eb805bdc1d4f55522d8cb1b1bc12`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `25c38885df53fabdfb3594976cf8d480b346094e56abd5104407ce088d000ddf`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `3cd1ed1fc4b4c3d0b06d2c1507525d8efbea6f272f01e364255dcefa7e98a42d`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `2580d1b77018d535052d266503134c85f33c135fcbdd71efb976ef92dd325ddd`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a45cb2c754379941a510c649f36b03de25623aa4e393b4652bd4603325c9ce49`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `dac20ec185d019363ec11ae7c7c9a984a559059e140809d54cf7176cfc3fb37b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `76abf48d6e9fa53397696498dc38c5d3ccd9594e4138a81b6c497ec81cb07b05`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6df2c8c8ef6d51f83560f3131f133c715ed3ea31a942350cb926b45443b5b323`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 1813.78 | 0.000912 |
| 2 | prompt / build_answer_prompt / probable | 1627.12 | 0.000782 |
| 3 | prompt / build_answer_prompt / probable | 1849.84 | 0.000902 |
| Консенсус | prompt / build_answer_prompt / probable | 5290.74 | 0.002596 |

Один запуск, мс: среднее 1763.579139, min–max 1627.120375–1849.836500, σ 97.607219.

Один запуск, USD: среднее 0.000865, min–max 0.000782–0.000912, σ 0.000059.

[Журнал повторов](../../../predictions.jsonl)
