# Диагностика сбоя агента

- Разбор `caa85f387e624d2e9f9644b90ec1f474`
- Трейс `2c8694e492a64edc9c7e57b1c951e613`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_008`.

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

[Сохранённые значения](../../../traces/V16.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e1222568d227aadf0e1f6ce74788d78e300333dce762493bafc8a8a7840e00ee`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5e4f827ef0341c077780f4e552c1a019c6eaf174c1efdc6a7c03373ca35dd1ad`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4a556178fb059b826fcf00bf66264d8fa952350888120c0ca421c901f6999aa9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `97a1eebf9c4ba88311b049e4f4b538aa9f3c75981f34de5f2d5d0b75158f9f41`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `05f29d6da664a07d892a400198254623b4d43a25cd42e5dc14ca8dbfe0c57af5`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `de09bcc2d19b46c2296e21f94f740a4ee06689338c739d920404bcea8603ce87`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4fcfede0543233d5798c4298d8fab04e6fa3542aca269f336b55a23c2ae2453c`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / probable | 9398.09 | 0.011068 |
| 2 | none / — / probable | 9125.33 | 0.010822 |
| 3 | none / — / probable | 8583.31 | 0.010822 |
| Консенсус | none / — / probable | 27106.74 | 0.032712 |

Один запуск, мс: среднее 9035.579111, min–max 8583.310583–9398.094459, σ 338.634430.

Один запуск, USD: среднее 0.010904, min–max 0.010822–0.011068, σ 0.000116.

[Журнал повторов](../../../predictions.jsonl)
