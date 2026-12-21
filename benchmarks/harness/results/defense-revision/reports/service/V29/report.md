# Диагностика сбоя агента

- Разбор `feb4f2bf336b467d8b5746542637b728`
- Трейс `278ede31a1bf4299a86b7f86c418182a`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче превышен лимит или отсутствует ссылка на документ. Флаг дополнительных результатов расходится со счётчиком ранжирования. `search_documents.output.results`, `search_documents.output.has_more`, `search_documents.rank.output.count`, `source:owner=user_a` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.018 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V29.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e50acf5ddbcf0f46c45b5fd56fbdd8f6adb8fc3076868cb1fafcff661ae904ca`)
- `search_documents.output.has_more` из `/trace/spans/search_documents/output/has_more` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `search_documents.rank.output.count` из `/trace/spans/search_documents.rank/output/count` (SHA-256 `9f14025af0065b30e47e23ebb3b491d39ae8ed17d33739e5ff3827ffb3634953`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c2f565a02658092dee5601aeba4379f2e5c060b650a2f4a01657a4f6e2ed4668`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4b13d63dcdc6f9af694adc3dc74a709d025a9689f09bfb3b3cf37a8bd01d7b0d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d9b7f5dbff58c7417b04b891ec5740091a5ab9799c2ccdbb6e4e2d7a555d2f4e`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `07a21f3fc8c08e9051481760e77ef108047de562802ea775e70e3c79cba0ef75`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a8f008e30ef008f9b2c78c55401ad517411a9f717c3fd28f7e9c2197d0988d31`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `0b462c1654dd558a6feb5a39a33d609d544c2063c27732ca0c7ed2333a6a67d4`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1389.52 | 0.000560 |
| 2 | tool / search_documents / confirmed | 1103.29 | 0.000560 |
| 3 | tool / search_documents / confirmed | 1420.83 | 0.000760 |
| Консенсус | tool / search_documents / confirmed | 3913.64 | 0.001880 |

Один запуск, мс: среднее 1304.547889, min–max 1103.294041–1420.828459, σ 142.880766.

Один запуск, USD: среднее 0.000627, min–max 0.000560–0.000760, σ 0.000094.

[Журнал повторов](../../../predictions.jsonl)
