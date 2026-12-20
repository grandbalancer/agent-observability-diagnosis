# Диагностика сбоя агента

- Разбор `90095cd77bd44a36821a2f4c4073b449`
- Трейс `001e1f4c9290408ab28a27cb28bc8aa2`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf', 'source_type': 'url'}`.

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

[Сохранённые значения](../../../traces/S46.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `2e6c51c886a67f85c281f8f55a1efa23f421cb41bf609e92145c4626e231661c`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `89c18c3ae147be138cfbb064e013b5da4884afb28c2ced82fbc99cd4baf1f6b9`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8e5f3b528fbede6dee86f571fc92239f98841113754cd4d46ef7cd27ce1790f3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f62c0f4601c3c215c3c7acc7cd3d51518d1a44a84027dcdd5f2ad4d8ba0bdb40`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2165aa6b481842a35bd1b950e52edcfad8acb04571dd3b19253abb3db0ae108b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c2f2a857c2e3243816615d6122b466390a5cd3ecfb3df002566a3d9d708dc89a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `115e35c55551db7fcd3313b726651ac8165f0143b191593467ed288a06d7a5a4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 3.54 | 0.000000 |
| 2 | — / — / unresolved | 3.61 | 0.000000 |
| 3 | — / — / unresolved | 3.00 | 0.000000 |
| Консенсус | — / — / unresolved | 10.14 | 0.000000 |

Один запуск, мс: среднее 3.380542, min–max 2.996083–3.607042, σ 0.273290.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
