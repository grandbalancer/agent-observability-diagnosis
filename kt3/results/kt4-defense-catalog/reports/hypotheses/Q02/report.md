# Диагностика сбоя агента

- Разбор `8fc5e7109f654d9eaea463871445f4e3`
- Трейс `d6cca2cf00b447b1a19b039a8863d372`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_044`, `doc_043`, `doc_042`, `doc_041`, фильтры `{'uploaded_at': {'gte': '2026-10-11', 'lt': '2026-10-15'}}`.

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

[Сохранённые значения](../../../traces/Q02.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `626b231c302435d78fe5bdf01f8d05842e33ad77dd1d17290cb1a32c69008f3b`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6dc27db33efdf06417cc5fe79d9c12514a8ac1dc18573effc1f76a075b4c2584`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `cbbb553726daff580d0e77a33a5ddc409465fe34b12cd98f23db20d9b133774f`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `23bc473b0f234111d3ac98eaaa156844dd54435ee2f6f4cf9ebd648115e46f29`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `65adc09d9f327d5c9e84c251c974912aca30859c3574db15767c624e54728ac3`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `4e554d69471ab48fb273552a9981134f2eb68d7afda2a113d8d24eb8874468f0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c853584f2f73a319082880858371d2185d83a9d738e1647ff87f9c8e4a3276f9`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6452.45 | 0.009634 |
| 2 | none / — / probable | 6743.56 | 0.009694 |
| 3 | none / — / probable | 8896.31 | 0.010904 |
| Консенсус | none / — / probable | 22092.32 | 0.030232 |

Один запуск, мс: среднее 7364.107250, min–max 6452.450750–8896.313000, σ 1089.931711.

Один запуск, USD: среднее 0.010077, min–max 0.009634–0.010904, σ 0.000585.

[Журнал повторов](../../../predictions.jsonl)
