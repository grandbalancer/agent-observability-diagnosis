# Диагностика сбоя агента

- Разбор `2fe64bc00dae4b61b6fb38bda0426939`
- Трейс `5f7abf3901194e2d92566a616204407c`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_027`, фильтры `{'format': 'pptx'}`.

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

[Сохранённые значения](../../../traces/Q20.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `0a363989229fa94518db3be9e48a694c21726dc91878582134fe6de42c34ec87`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `cd5790baa4843c19c4d3d262176ad8b10d75b827d1912d310b8b8b4dedd65fca`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ce060866cb19285a6107007913d7eab6652b27172542858648b51f49dbc85d5b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `30378267b530a2f6fd1bfc69f8fef4694c0908f6d28c493236ef6b0e639bf79d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `9df7757386478e16384bf854dbbaeab81d9a0c85140e0ed5dbbc5b796bf731a4`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `0244efb749bbe0a2c1228888c421e4c1d9347a8baf84a432bdb34c4a679e7030`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `09143b62a17bb293a9d972ed9d0d6225f0462db53b894d0df656cb64d3df5dcb`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3749.54 | 0.008364 |
| 2 | none / — / probable | 3810.26 | 0.008204 |
| 3 | none / — / probable | 3418.35 | 0.008234 |
| Консенсус | none / — / probable | 10978.15 | 0.024802 |

Один запуск, мс: среднее 3659.382792, min–max 3418.348709–3810.262084, σ 172.230346.

Один запуск, USD: среднее 0.008267, min–max 0.008204–0.008364, σ 0.000069.

[Журнал повторов](../../../predictions.jsonl)
