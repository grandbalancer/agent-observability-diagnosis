# Диагностика сбоя агента

- Разбор `6b2888adb4ed419eb83f1741d4102494`
- Трейс `49296454386d44cba734c9b4b0812fd7`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы позиция документа в предыдущей выдаче и выбор агента, действие `search`, документы `doc_012`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | История в промпте расходится с историей сессии. `build_parse_prompt.output`, `session.context`, `build_parse_prompt.output.context` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.010 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q22.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ade237d09bf23a06341614213ff404dee1bf6c0f85fe68edaec892dcbde32862`)
- `session.context` из `/trace/session/context` (SHA-256 `90062ee4f9f5b9eb0cb2f5031f3f7b596a1af3207bafc48490e5194bb16d5110`)
- `build_parse_prompt.output.context` из `/trace/spans/build_parse_prompt/output/context` (SHA-256 `8b73bd9167029a1d78f4f1fb88081e71055f44fa1d5df5c04ee1a156116d0bec`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `b7ea48aaab340c64f96e7aeb6887108d7e428a122397552a7b3ac4f1a15c515d`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `a3e41618490d72e1e81f619119b0303175889533dc2fa0276eb011f3f506420a`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `748a6a82d4b8dd57252326770507ccb9c5c46ee5c8b6bdcea35d74263fc25cd8`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `bffb61166564bb5bde8a3ba046de83cd04bca007159c27dd3a07207124772f10`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a4f381ca7bf5ef7870348c6ae0bb93126706832cf9158505dc183b0347121163`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / confirmed | 1668.62 | 0.000754 |
| 2 | prompt / build_parse_prompt / confirmed | 1891.77 | 0.000854 |
| 3 | prompt / build_parse_prompt / confirmed | 1994.47 | 0.000844 |
| Консенсус | prompt / build_parse_prompt / confirmed | 5554.86 | 0.002452 |

Один запуск, мс: среднее 1851.621528, min–max 1668.623166–1994.467750, σ 136.021613.

Один запуск, USD: среднее 0.000817, min–max 0.000754–0.000854, σ 0.000045.

[Журнал повторов](../../../predictions.jsonl)
