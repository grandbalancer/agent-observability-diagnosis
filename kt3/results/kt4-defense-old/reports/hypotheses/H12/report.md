# Диагностика сбоя агента

- Разбор `f71b0c493281484691361ff6b17aa7ef`
- Трейс `864aee57bae34482a0865acd708156c5`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H12.json)

- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b7791a3005bacff67b46ace155cb995ea81be67f5bcb4f22bea7a0d9db9ad796`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `1b92dd74bc58e5ef591d59b20a25c883fc38eb3c0d0ace982ceeb8e659fbb171`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `70839e5a02e5500bcf9a44eea6268ca28d053ec8daf106bd2d7aed6b58729dec`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9d7fec72429a4033b26e16d4140f1780317d2c6094d2419ab53460f56081a40c`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `478cb18dbab2c5c5700436eaf9344d4bc34d0df763475cb556db13d0fb9b13aa`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `8cf13a960ad5816a4d38719666fa19b62a091b8613642a24009a6da03be4935a`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `10269a4ae862d2f0f215ca52f3bf8ee012b7b7803216dff4c9ea9bc4f7471ec9`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / compose_answer / probable | 1176.37 | 0.000564 |
| 2 | model / compose_answer / probable | 1604.47 | 0.000774 |
| 3 | model / compose_answer / probable | 1785.31 | 0.000814 |
| Консенсус | model / compose_answer / probable | 4566.15 | 0.002152 |

Один запуск, мс: среднее 1522.050111, min–max 1176.370458–1785.307084, σ 255.337786.

Один запуск, USD: среднее 0.000717, min–max 0.000564–0.000814, σ 0.000110.

[Журнал повторов](../../../predictions.jsonl)
