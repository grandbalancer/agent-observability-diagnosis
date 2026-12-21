# Диагностика сбоя агента

- Разбор `b7870ac639604619b85d91abe97a7b95`
- Трейс `731e5493271c4061981ef959b577d9f1`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы позиция документа в предыдущей выдаче и выбор агента, действие `search`, документы `doc_012`.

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

[Сохранённые значения](../../../traces/Q28.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `96f8ab9a3a88f41cc98d8ea3256373d10f41325c68771aafef6f406dcef2155a`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `session.query` из `/trace/session/query` (SHA-256 `6ae62a2d73658a1c72ca98baf6a592f3e755f0a7ac1d78fe8fd1e89268e64f1b`)
- `session.context` из `/trace/session/context` (SHA-256 `90062ee4f9f5b9eb0cb2f5031f3f7b596a1af3207bafc48490e5194bb16d5110`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `3c8021dc9ac50991db5bffff946d924ec73f65266ba1229883a89aa895046988`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5f80120df122b07b0e0cf0d91cf5765098fd7ef9c8cebb746c110de446fd7167`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `0d3c89e13b175122fe22a6761d88c78f603d66865be99e40e93362f2e90a3e72`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c651bc716b0cf38783abcb2959c24b19bc94f18c6cfc23b32c5f9ef0642c44ff`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `d209d2328a90e8d692f9f40dab3f987a53b9289433d8a83e5dd1e66eacde15b2`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ddcb3a7b70c7de218ccdfa16bdaf48e5384bda8cd6cedd3626b70264e3e66fa8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 11.39 | 0.000000 |
| 2 | none / — / probable | 12.25 | 0.000000 |
| 3 | none / — / probable | 11.44 | 0.000000 |
| Консенсус | none / — / probable | 35.08 | 0.000000 |

Один запуск, мс: среднее 11.694431, min–max 11.394417–12.248375, σ 0.392149.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
