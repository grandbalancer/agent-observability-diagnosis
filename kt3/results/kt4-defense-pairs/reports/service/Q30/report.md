# Диагностика сбоя агента

- Разбор `5e19e651ebde4a2bbaaab27c2acdd798`
- Трейс `3add28f1588a4af496777e59fd5ad0f0`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_041`, `doc_042`, фильтры `{'format': 'docx'}`.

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

[Сохранённые значения](../../../traces/Q30.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ae4eecb12028128df64dc191be3032b0d24874934a440e23ce7901fb19ee919d`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `b3497864e8626d823a5b7e39e0848c360390f54467f67c208b1d5004528dd9ed`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `1bcfc0f1f3d24f0cf347b0e49385872ea7e352a182a26302ebf185b0cbec2fa3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `c7f91ed1d0a32ee62dd2ceb0552f44ef989da7b6461c7b76dbdb8bca20e26ece`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `954cb17abe8bc66a535ca31a98cdb27cbefe4a192fbfeb9d9c7d976746a1ada7`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `c4c3d416b0dea0a45a2b6d138cb4a307104d1b8366595882bff050c239b972d4`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `1092063b343f131d02a7998ea923c832ab589a033713866b9173ee484b7966b2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6231.90 | 0.009186 |
| 2 | none / — / probable | 5107.49 | 0.008686 |
| 3 | none / — / probable | 5239.40 | 0.008966 |
| Консенсус | none / — / probable | 16578.80 | 0.026838 |

Один запуск, мс: среднее 5526.265597, min–max 5107.494917–6231.897250, σ 501.854604.

Один запуск, USD: среднее 0.008946, min–max 0.008686–0.009186, σ 0.000205.

[Журнал повторов](../../../predictions.jsonl)
