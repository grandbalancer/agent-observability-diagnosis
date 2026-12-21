# Диагностика сбоя агента

- Разбор `b96bea1654444cbcb44d060f28ee65ef`
- Трейс `c47fec7021294048a71c581f9ff156ad`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_023`.

Источник не подтвердил `filters.content_date`.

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

[Сохранённые значения](../../../traces/S76.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `f0e2b2ed7f3a3b3b1929b97a07d7f54abdf4933e6c70673dd538e53bca2aefcb`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `7cdea6dc8e56e543ab4c368c72ed2c5e6d2cff6a5b3c348e31dfc0ca668aa2cb`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0ebd873aca32ef9455abb1af54ef8bfe1b0133e26dd2eef1b8b2852dae93219e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `3a469041f9f5f12ccc0b5572bd7ecfbf477dfb42af52a23c3caa9d02b1b9ead6`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9fe1f4090bea4d8dd7a5ea39e14bba6f1af8faa12a85ff04c4daf832bf897a54`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `8697d6e6c3db6412e417d41dee6a1f512720adb19f47d1f1ea53af61f0cd963a`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `9cbd8eb46b75ef29a4ef5fb8f87387cecce30b7537de718a8808731b9aa6a714`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6747.75 | 0.009796 |
| 2 | none / — / probable | 6589.80 | 0.009696 |
| 3 | none / — / probable | 7523.67 | 0.009996 |
| Консенсус | none / — / probable | 20861.22 | 0.029488 |

Один запуск, мс: среднее 6953.739333, min–max 6589.803625–7523.667292, σ 408.125751.

Один запуск, USD: среднее 0.009829, min–max 0.009696–0.009996, σ 0.000125.

[Журнал повторов](../../../predictions.jsonl)
