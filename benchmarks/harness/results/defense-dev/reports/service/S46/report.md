# Диагностика сбоя агента

- Разбор `7517c3a8f7914496874ba987840f16e5`
- Трейс `001e1f4c9290408ab28a27cb28bc8aa2`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf', 'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Промпт содержит другую схему фильтров. `build_parse_prompt.output`, `git:schema`, `build_parse_prompt.output.schema` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.005 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S46.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `89c18c3ae147be138cfbb064e013b5da4884afb28c2ced82fbc99cd4baf1f6b9`)
- `git:schema` из `/code_reference/parse_schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `build_parse_prompt.output.schema` из `/trace/spans/build_parse_prompt/output/schema` (SHA-256 `8047177464aeb6ba9bf13b846d40ea1da0c550c93a2dfd58060aa5fdbbdfb57e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `8e5f3b528fbede6dee86f571fc92239f98841113754cd4d46ef7cd27ce1790f3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f62c0f4601c3c215c3c7acc7cd3d51518d1a44a84027dcdd5f2ad4d8ba0bdb40`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `2165aa6b481842a35bd1b950e52edcfad8acb04571dd3b19253abb3db0ae108b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c2f2a857c2e3243816615d6122b466390a5cd3ecfb3df002566a3d9d708dc89a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `115e35c55551db7fcd3313b726651ac8165f0143b191593467ed288a06d7a5a4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1977.69 | 0.000834 |
| 2 | prompt / build_parse_prompt / confirmed | 2025.50 | 0.001004 |
| 3 | prompt / build_parse_prompt / confirmed | 1669.88 | 0.000864 |
| Консенсус | prompt / build_parse_prompt / confirmed | 5673.08 | 0.002702 |

Один запуск, мс: среднее 1891.025250, min–max 1669.883708–2025.498250, σ 157.583846.

Один запуск, USD: среднее 0.000901, min–max 0.000834–0.001004, σ 0.000074.

[Журнал повторов](../../../predictions.jsonl)
