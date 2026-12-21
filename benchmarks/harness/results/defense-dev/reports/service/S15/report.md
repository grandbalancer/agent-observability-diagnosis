# Диагностика сбоя агента

- Разбор `3d05f68ff62f4189b4be27c687ba9fd2`
- Трейс `4afaadf57da54646a91b073500afeed5`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pptx'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Фильтр разбора расходится с явно указанным в запросе. `parse_query.input.query`, `parse_query.output.filters`, `build_parse_prompt.output`, `parse_query.input` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{'format': 'pptx'}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S15.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `80a9f50a0dfc08cc9d2ac23a701a9139cb435dd22923da92f84292fce2615568`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `705fa7cb096494c38f808c8978bc52b0e2aed95d606ee1de42d0d21fe89078e3`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `adec53dce46147425827bbb1ae70b841204665a060ecde580dabfe4961ba1e8e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 1795.44 | 0.000812 |
| 2 | model / parse_query / confirmed | 1696.13 | 0.000792 |
| 3 | model / parse_query / confirmed | 1520.96 | 0.000742 |
| Консенсус | model / parse_query / confirmed | 5012.53 | 0.002346 |

Один запуск, мс: среднее 1670.843472, min–max 1520.963041–1795.442250, σ 113.472700.

Один запуск, USD: среднее 0.000782, min–max 0.000742–0.000812, σ 0.000029.

[Журнал повторов](../../../predictions.jsonl)
