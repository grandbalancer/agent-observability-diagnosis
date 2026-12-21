# Диагностика сбоя агента

- Разбор `e8d5c5ea82584ac8976510657054adbc`
- Трейс `d289482b09f94dcf92d90b4d057bbb53`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_053`.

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

[Сохранённые значения](../../../traces/V03.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `19eb8a8a7c7bc1a0275ea8d06d4c7bb71c536e572eba4a84e09d5028b8d0ff06`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `e8fa94df7fe890093658dd93312b1ebfb47819a55d50b27e88280e4a4e6b2af5`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `de6b42108bff3d0bbdb2682b0f9e919d7f1a5f5baf7a7e9c614ae1f2463f3a05`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8b5bc517b4ed2fc25ef3a529077eeb81427a5e9c6a5a838f2c7aa0a8b370f7d7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `21ec4c1477e6f6e4b4df6563d75eaa450c40fb66e6f6cbb10ebb39451e7bec96`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a87d207771108c387e82297104aefc79daa8b631ba7346084eeb844c248862c5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6c24be6b033436a6e085c6d25690fa7622a6915eb65d67d0654b0b7267e4cde8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4618.47 | 0.008668 |
| 2 | none / — / probable | 7632.33 | 0.010198 |
| 3 | none / — / probable | 4649.97 | 0.008618 |
| Консенсус | none / — / probable | 16900.76 | 0.027484 |

Один запуск, мс: среднее 5633.587750, min–max 4618.469708–7632.328375, σ 1413.381538.

Один запуск, USD: среднее 0.009161, min–max 0.008618–0.010198, σ 0.000733.

[Журнал повторов](../../../predictions.jsonl)
