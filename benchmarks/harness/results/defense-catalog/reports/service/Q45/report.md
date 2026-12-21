# Диагностика сбоя агента

- Разбор `d0d331c29b4e47babb35ec8494f193e0`
- Трейс `3475adee72b3460780aa74ac348ecf97`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'docx'}`.

Повтор не подтвердил причину по всем условиям.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | В блоке разбора пропущены время запроса или реплики сессии. История в промпте расходится с историей сессии. `build_parse_prompt.output`, `trace.metadata.now`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 3 из 12, 0.003 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q45.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `89ea92829f92782dc0643e690c618c3fffac14b00ba2758de32b431a559c1e0a`)
- `trace.metadata.now` из `/trace/metadata/now` (SHA-256 `545813b78136d4d86ed14d37a886a0a716e6738552428cb660f9266c6991996a`)
- `session.context` из `/trace/session/context` (SHA-256 `07baf7a62c6abda53b579fc94bfd9413ee6837c57b4b296278e9e7e3076b5d07`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5d6e7ae2fc09d2f3b543d3f3c5a85b44192fab5c03cce70f63f05ac265380d4b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `60cc7a48420e432e966a0086cc20fbb228c8dd29d83251683316ecba2b4139f3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `38dbdf3be7d5297a5cdac4a573b9cb3196a1bd3662759efa16d6179627da1d74`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `9faa974672d891176ca7faab9199e43783c8bc243e55940dc65e25a69f36ab81`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a6b8a7253704f8236af77526fd473b590d7a1cbdea2aeefb65497bcd063ccd40`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2346.60 | 0.001084 |
| 2 | prompt / build_parse_prompt / probable | 1784.33 | 0.000894 |
| 3 | prompt / build_parse_prompt / probable | 1888.58 | 0.000864 |
| Консенсус | prompt / build_parse_prompt / probable | 6019.51 | 0.002842 |

Один запуск, мс: среднее 2006.503708, min–max 1784.328667–2346.603583, σ 244.223900.

Один запуск, USD: среднее 0.000947, min–max 0.000864–0.001084, σ 0.000097.

[Журнал повторов](../../../predictions.jsonl)
