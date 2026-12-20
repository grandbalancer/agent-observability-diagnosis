# Диагностика сбоя агента

- Разбор `f74b31040719424d96559f885a4e7d56`
- Трейс `9d48074c6bb54232975fb7ac7edec5b1`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Флаг дополнительных результатов расходится со счётчиком ранжирования. `search_documents.output.has_more`, `search_documents.rank.output.count`, `source:owner=user_a` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S19.json)

- `search_documents.output.has_more` из `/trace/spans/search_documents/output/has_more` (SHA-256 `fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa`)
- `search_documents.rank.output.count` из `/trace/spans/search_documents.rank/output/count` (SHA-256 `a46e37632fa6ca51a13fe39a567b3c23b28c2f47d8af6be9bd63e030e214ba38`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `694dbe98e975f940d6fc187a710d6c23b25d4e907019d76a41089923f9b768d3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `323a3364f00f85057b04f8bcec473d4c1de93b0238ec156fdf71e287dd6838f7`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1f63714e199aacfe8f907080617495078979c45dfe978aab12bc94f531fae473`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `b7d33213bb3b8bffcfe9aa989142cc4f7cf3ff0b5bf130ecd8e0b49bd798e919`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1483.03 | 0.000756 |
| 2 | tool / search_documents / probable | 1461.79 | 0.000756 |
| 3 | tool / search_documents / probable | 1364.35 | 0.000736 |
| Консенсус | tool / search_documents / probable | 4309.17 | 0.002248 |

Один запуск, мс: среднее 1436.388639, min–max 1364.352750–1483.026250, σ 51.669813.

Один запуск, USD: среднее 0.000749, min–max 0.000736–0.000756, σ 0.000009.

[Журнал повторов](../../../predictions.jsonl)
