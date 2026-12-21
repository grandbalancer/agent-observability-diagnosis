# Диагностика сбоя агента

- Разбор `14a7d643feb647c6bc5eea3b123bd612`
- Трейс `4a8c23ca1b8a4c8ea8138e448bd0eeca`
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
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V19.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `25c6daac563b88cc583b862826da0cdaa2363c72aebfc24780a09d53882570ed`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cc6a6d96ea74fe8ba295c528740d14b4a5f3075da8893005868c4baddc28f6d2`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `ed9f39e59a992c757c5f3e3d6a8aa98d67e4453ee5e4d9c9b9bb3fc709c9dc8b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `5e7d38002dcda3b15a3fe0dda0a217d5a802f416d6e32b67881e7ac77556746a`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `ec373cdf4cf9f002ce367ffadc72c5b9bd72dfa24b170fce7388429a7e488d41`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fcb1d7d94ae115c12374ec5acf2fa2e406ab6d4510993d3ee7a0c581d37ae61f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `a27643be33a5f5fde614179d41effa8e3de10dfab487a1f219c7c55817771111`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `049a84dfa5cf5b3bb6bcca992a29642dec3220646fa28f36aec91c18e66cdbf3`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 19.95 | 0.000000 |
| 2 | prompt / build_answer_prompt / probable | 20.17 | 0.000000 |
| 3 | prompt / build_answer_prompt / probable | 19.31 | 0.000000 |
| Консенсус | prompt / build_answer_prompt / probable | 59.43 | 0.000000 |

Один запуск, мс: среднее 19.808819, min–max 19.309709–20.168958, σ 0.364291.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
