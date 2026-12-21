# Диагностика сбоя агента

- Разбор `1411fe6f8d994689af331a7fa55907e0`
- Трейс `62f8d6fb257e4a61924b99f7ec608e07`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V07.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ca013b9c206b89e8e52342d8e934c56b50fa9017abe6488a9da30f808c7520c8`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `41330a9a537365cf786492c98ddb17a2a7d37b187c4bf93eed4b5d45b4287b7d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ba85659079608293aa7c5c945282b8d78bd4c32e2ea21bbce1805f842825ce17`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ab442cfbfc3f6684ea394aed06876ae169c7779c36516fca80de7f36bade78fb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 19.15 | 0.000000 |
| 2 | prompt / build_parse_prompt / probable | 20.63 | 0.000000 |
| 3 | prompt / build_parse_prompt / probable | 21.49 | 0.000000 |
| Консенсус | prompt / build_parse_prompt / probable | 61.27 | 0.000000 |

Один запуск, мс: среднее 20.422584, min–max 19.151292–21.490250, σ 0.965670.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
