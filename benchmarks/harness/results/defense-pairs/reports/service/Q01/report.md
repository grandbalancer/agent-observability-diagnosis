# Диагностика сбоя агента

- Разбор `a62b7377c56c44afb128ec1ce852b97a`
- Трейс `98e2e8af4d3b4fa89263ac3b78a18021`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `b_001`, фильтры `{'format': 'txt', 'source_type': 'file', 'filename': 'apple.txt'}`.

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

[Сохранённые значения](../../../traces/Q01.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `d25b1f21a0e1d70b13390f56726f943fa960490659010e60a958fe390da278f3`)
- `source:owner=user_b` из `/lookups/source_by_owner/user_b` (SHA-256 `12b6e08fcf0af3b82d4cd276589508b01eba8a4a1a7a70d4bb51da9bc9ec9557`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `68f5458b3885ab00e8538ea42d929e0692b2a16f47463594bb9b77e7e45bb1d0`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `4c83aff79cafbacb85e5852947b98062477c8bda6f941012d24c747bf6e02de9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `393a1d08b2bfc2306f5f2c2cdaa91a2ef4e4bd3e4930e649ba9996eb68ae262f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4e8a0401d7637d711258e7b5559f6eb57b56959b8afe55e87de305c7b391b627`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fc2fdd03be4a97a54753301f02fb5352267bdff78516ea5cb92c9c6a063603d7`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `02d7ba193da7fcd84c5cdf326288573b7155357cd77a14d3df8ca65dbe95be13`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3758.63 | 0.003078 |
| 2 | none / — / probable | 3078.99 | 0.002768 |
| 3 | none / — / probable | 3083.16 | 0.002838 |
| Консенсус | none / — / probable | 9920.78 | 0.008684 |

Один запуск, мс: среднее 3306.926250, min–max 3078.988708–3758.630125, σ 319.407413.

Один запуск, USD: среднее 0.002895, min–max 0.002768–0.003078, σ 0.000133.

[Журнал повторов](../../../predictions.jsonl)
