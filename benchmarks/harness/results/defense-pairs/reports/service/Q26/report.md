# Диагностика сбоя агента

- Разбор `9a73130c00974c56b8b37bdf570639bf`
- Трейс `12a022c8757f4927b3988aae11168b4f`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `refuse`.

Эталон предложила модель. Инженеру нужно сверить его с запросом.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Действие разбора расходится с принятым эталоном итога. `parse_query.output.action` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 10 из 20, 0.023 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 5 | 5 | 5 | 0/5 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q26.json)

- `parse_query.output.action` из `/trace/spans/parse_query/output/action` (SHA-256 `6ad21f9d2ea182f9fe66f7791944c3bfa4eb4281c1609ca95e82a89c65e6a413`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `9b4c796f9286f5161919bade942e5dbfdfe606396a71bdc8a633133dd5d4c59a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7597c59bf361e7c03cb160ec7967f3812e86c79b9366cc80332a6b4c44e0f28b`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `d615d8d2a57fcee467e0100a66d781cfd6720a3dfeb81e286bbd6afb947d1b24`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `adec53dce46147425827bbb1ae70b841204665a060ecde580dabfe4961ba1e8e`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `b6aaeb72d55dbd29b453b66b81ffbbc8db8ea925869406fd5276023c3603edfc`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `3ca26657c192d58625c043105a200546c6882f6c1e6950e05013e48918cc13c5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 3940.36 | 0.008168 |
| 2 | model / parse_query / probable | 3653.47 | 0.008048 |
| 3 | model / parse_query / probable | 3615.58 | 0.007978 |
| Консенсус | model / parse_query / probable | 11209.41 | 0.024194 |

Один запуск, мс: среднее 3736.470514, min–max 3615.583750–3940.355083, σ 144.995590.

Один запуск, USD: среднее 0.008065, min–max 0.007978–0.008168, σ 0.000078.

[Журнал повторов](../../../predictions.jsonl)
