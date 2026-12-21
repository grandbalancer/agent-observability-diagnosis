# Диагностика сбоя агента

- Разбор `af34695907e04823aafe330a088439cd`
- Трейс `3a71714cee89488e8b4f0f48d28eba46`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_068`, фильтры `{'filename': '068_CONTRACT.md'}`.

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
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6500239caca69e6d339ee5f0c1bc411497e94f44595fba476a5c29ffdbe0f555`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `059c22028f2825c79b803c58437df97b847f588b192cc1fd598dfe9608607f8a`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `1c526407c23d9ad04b5465a789f0a5a4baa6b00dac4672d6f2f579bf9bd51b0d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `37030bd04d13806c873df08c877971597f7a29f50fee4443cc23ef9835e407a4`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a3ca3c2cd6ff66cc9ce70f46da40340129b5e3be90077f8d528c14c2fd84a4f4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `474bbe2180551ab351dfe8970aa4af085ce55193e956aa15c7bbf0484261a45e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3296.64 | 0.007948 |
| 2 | none / — / probable | 3267.43 | 0.007958 |
| 3 | none / — / probable | 3584.08 | 0.008078 |
| Консенсус | none / — / probable | 10148.16 | 0.023984 |

Один запуск, мс: среднее 3382.718708, min–max 3267.433291–3584.081625, σ 142.883505.

Один запуск, USD: среднее 0.007995, min–max 0.007948–0.008078, σ 0.000059.

[Журнал повторов](../../../predictions.jsonl)
