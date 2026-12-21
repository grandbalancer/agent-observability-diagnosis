# Диагностика сбоя агента

- Разбор `79b1c8b859b94443a153b938a921ec8f`
- Трейс `52de035fcdf3409eaa93958dbef73c9d`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы имя файла в запросе и каталог пользователя, действие `search`, документы `doc_068`.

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

[Сохранённые значения](../../../traces/Q23.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a67399e1959cdbc2b66d2443ffde8ec15957e3a4f84a5335023b48a50d093aa5`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `session.query` из `/trace/session/query` (SHA-256 `cd9d415882fd54bc19e92d57c01d451e8c30f2c1259ce73eedd251cbf5f6ccc5`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6500239caca69e6d339ee5f0c1bc411497e94f44595fba476a5c29ffdbe0f555`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `059c22028f2825c79b803c58437df97b847f588b192cc1fd598dfe9608607f8a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `1c526407c23d9ad04b5465a789f0a5a4baa6b00dac4672d6f2f579bf9bd51b0d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `37030bd04d13806c873df08c877971597f7a29f50fee4443cc23ef9835e407a4`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a3ca3c2cd6ff66cc9ce70f46da40340129b5e3be90077f8d528c14c2fd84a4f4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `474bbe2180551ab351dfe8970aa4af085ce55193e956aa15c7bbf0484261a45e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6.01 | 0.000000 |
| 2 | none / — / probable | 14.94 | 0.000000 |
| 3 | none / — / probable | 10.40 | 0.000000 |
| Консенсус | none / — / probable | 31.36 | 0.000000 |

Один запуск, мс: среднее 10.451764, min–max 6.013917–14.938458, σ 3.643592.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
