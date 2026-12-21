# Диагностика сбоя агента

- Разбор `59f6e0db56aa4ff1a5fcf57d8239f755`
- Трейс `f7d81754c0d64475914dea04a487fb35`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_038`.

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

[Сохранённые значения](../../../traces/Q40.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `5e6c96b0a3f6b585933a0eb7f95c0e19029e1e72f5af30737e404b2f1233fd54`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `fb22ceee0e058b4de8add6a1684f9aaf337f9c48e83d06c200b39472993c759e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `22458c1f3a63f78c0b956b48287a3eba56256863518d5b2624c80110d7225bb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `287c8ac458989a785d56930c9dc357cd2d3c2480489140f4339a45f08e38a7d6`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c518d8e726ba6fd520c61476247fa71ee08ee9df20d9c92dc6e8de388d552917`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `3bf6ad357384cfcee7dead1fe1b59812885d1aa61747680be5c6dfc685868fad`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3573d010c3181bc239f1092008a9a08c96af2a0e30076675ceef5b8d097f7413`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3804.49 | 0.008410 |
| 2 | none / — / probable | 3227.60 | 0.008120 |
| 3 | none / — / probable | 3182.58 | 0.008080 |
| Консенсус | none / — / probable | 10214.66 | 0.024610 |

Один запуск, мс: среднее 3404.886611, min–max 3182.577708–3804.485583, σ 283.156232.

Один запуск, USD: среднее 0.008203, min–max 0.008080–0.008410, σ 0.000147.

[Журнал повторов](../../../predictions.jsonl)
