# Диагностика сбоя агента

- Разбор `ee29b4adbd49446186c0fd7872c7e867`
- Трейс `99bafce961d74802b715892bd8627d29`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_038`, фильтры `{'format': 'md'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/H05.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `6cd51255b235bc2ede2ea79adaf0d1f68e4f2bea371fb76dd117a5279ab9ab09`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f62b68a5d541ea8a6fea33fce1b60de7795efb4d2ad3453c6dcfbd6c47b5a347`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `c6cad4cfe177ed62bde210c3e3966884b8f3afcf3ffd26fe985f003f0ca20837`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `b58ebf8b2990889474e66ab4fd1ae9b57bf7655dd2e0dc9f0ef23b99d1a782ba`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `54ef40eedce3fb37de7712ba28c57ecdb546c83b225996d05f134e634591be94`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a522c2d9a370bcf331cd124584503970edf90bc1cf6a101d3472aecc8ea2b600`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f65f01f692f87fb682899c8d2b85cfc4412da32afbddc8d7b388d8baee4bf7a1`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f3ae5a21c81db7ac3a10f92832a73f385dea48d2b13d6aa998c7454ae6f8bbcf`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 3.64 | 0.000000 |
| 2 | prompt / build_answer_prompt / probable | 2.83 | 0.000000 |
| 3 | prompt / build_answer_prompt / probable | 3.11 | 0.000000 |
| Консенсус | prompt / build_answer_prompt / probable | 9.58 | 0.000000 |

Один запуск, мс: среднее 3.193570, min–max 2.826417–3.639833, σ 0.336754.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
