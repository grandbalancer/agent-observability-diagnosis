# Диагностика сбоя агента

- Разбор `d1d68c09bef4491d8ab8b2d16b607c31`
- Трейс `8ca08af9ba574f949b46b6baeb3b5102`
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

Попыток 6 из 12, 0.006 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V24.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `d2cba55e7e1562fc7886112795449a43ed70446941ae8c2963162d056ce3035d`)
- `git:schema` из `/code_reference/parse_schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `build_parse_prompt.output.schema` из `/trace/spans/build_parse_prompt/output/schema` (SHA-256 `8047177464aeb6ba9bf13b846d40ea1da0c550c93a2dfd58060aa5fdbbdfb57e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4b13d63dcdc6f9af694adc3dc74a709d025a9689f09bfb3b3cf37a8bd01d7b0d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d9b7f5dbff58c7417b04b891ec5740091a5ab9799c2ccdbb6e4e2d7a555d2f4e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e5b83f55ee14e48ec12413a33388d493aeeaa7a5b728123509499dfe6e6476b5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `37f251997743b0efb9cd65b546f31b983cd9f2009f1d6ca34ef05c280bfefa25`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `50abd1ceceb1bb05244ea1659e837e1039690404face36197349c3672e8a6434`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1727.75 | 0.000582 |
| 2 | prompt / build_parse_prompt / confirmed | 1006.88 | 0.000582 |
| 3 | prompt / build_parse_prompt / confirmed | 1151.30 | 0.000582 |
| Консенсус | prompt / build_parse_prompt / confirmed | 3885.93 | 0.001746 |

Один запуск, мс: среднее 1295.310334, min–max 1006.880750–1727.754917, σ 311.416261.

Один запуск, USD: среднее 0.000582, min–max 0.000582–0.000582, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
