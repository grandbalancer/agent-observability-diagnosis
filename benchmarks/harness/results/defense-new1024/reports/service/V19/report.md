# Диагностика сбоя агента

- Разбор `88927781426249b7934fe95f8802f917`
- Трейс `0b3de6560bde46619aa8144eeed325a6`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.011 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V19.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `25c6daac563b88cc583b862826da0cdaa2363c72aebfc24780a09d53882570ed`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cc6a6d96ea74fe8ba295c528740d14b4a5f3075da8893005868c4baddc28f6d2`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `ed9f39e59a992c757c5f3e3d6a8aa98d67e4453ee5e4d9c9b9bb3fc709c9dc8b`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `a27643be33a5f5fde614179d41effa8e3de10dfab487a1f219c7c55817771111`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5e7d38002dcda3b15a3fe0dda0a217d5a802f416d6e32b67881e7ac77556746a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ec373cdf4cf9f002ce367ffadc72c5b9bd72dfa24b170fce7388429a7e488d41`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fcb1d7d94ae115c12374ec5acf2fa2e406ab6d4510993d3ee7a0c581d37ae61f`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `049a84dfa5cf5b3bb6bcca992a29642dec3220646fa28f36aec91c18e66cdbf3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 2232.49 | 0.000838 |
| 2 | prompt / build_answer_prompt / confirmed | 1989.08 | 0.000768 |
| 3 | prompt / build_answer_prompt / confirmed | 2527.31 | 0.001018 |
| Консенсус | prompt / build_answer_prompt / confirmed | 6748.88 | 0.002624 |

Один запуск, мс: среднее 2249.626389, min–max 1989.075125–2527.311792, σ 220.067961.

Один запуск, USD: среднее 0.000875, min–max 0.000768–0.001018, σ 0.000105.

[Журнал повторов](../../../predictions.jsonl)
