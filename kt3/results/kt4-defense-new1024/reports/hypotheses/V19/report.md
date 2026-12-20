# Диагностика сбоя агента

- Разбор `bcbdcdc66fc4417baaca90f8a7691439`
- Трейс `0b3de6560bde46619aa8144eeed325a6`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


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
| 1 | prompt / build_answer_prompt / probable | 1732.69 | 0.000758 |
| 2 | prompt / build_answer_prompt / probable | 1397.97 | 0.000578 |
| 3 | prompt / build_answer_prompt / probable | 2005.94 | 0.000938 |
| Консенсус | prompt / build_answer_prompt / probable | 5136.61 | 0.002274 |

Один запуск, мс: среднее 1712.202986, min–max 1397.972459–2005.943417, σ 248.625628.

Один запуск, USD: среднее 0.000758, min–max 0.000578–0.000938, σ 0.000147.

[Журнал повторов](../../../predictions.jsonl)
