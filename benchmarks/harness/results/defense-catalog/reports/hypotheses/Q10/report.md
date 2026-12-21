# Диагностика сбоя агента

- Разбор `51eeb42fc62c43008cc290023d18b365`
- Трейс `2bc09d573e0e4b979cae5c24a1937e84`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Промпт содержит другую схему фильтров. `build_parse_prompt.output`, `git:schema`, `build_parse_prompt.output.schema` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q10.json)

- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6f88c98af2580403fdb0304dc102161ba3ff3abc34a67dfbb61f8def3e876d68`)
- `git:schema` из `/code_reference/parse_schema` (SHA-256 `b0e6f9df6c78042ce9782d5a616eec338a5c34431ae939db45b84966540d00fb`)
- `build_parse_prompt.output.schema` из `/trace/spans/build_parse_prompt/output/schema` (SHA-256 `8047177464aeb6ba9bf13b846d40ea1da0c550c93a2dfd58060aa5fdbbdfb57e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `44289597c18549e11abf0bd40fdb6d7d6d9e1b294e6dbbb9e6326309f9126fe3`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `95dfb5b79891d1db82825f4ae0ef8c34ad92a649e572956dde7b0f5a08e76eb8`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `cb8efd86a23bfa494a7f1268d23ad91865e36e4e19296bc30fb16cbe29d1506a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `58210771cb3e9dac8cdb970bbd6e254e71bb13279a2362764a8048b6dfcafda0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `6f142c42a8f0faf3bb60c094859624d41d2a7628debb7c282d8e017827d692f2`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 1674.76 | 0.000778 |
| 2 | prompt / build_parse_prompt / probable | 1726.58 | 0.000818 |
| 3 | prompt / build_parse_prompt / probable | 1229.20 | 0.000588 |
| Консенсус | prompt / build_parse_prompt / probable | 4630.55 | 0.002184 |

Один запуск, мс: среднее 1543.515986, min–max 1229.202708–1726.583666, σ 223.257713.

Один запуск, USD: среднее 0.000728, min–max 0.000588–0.000818, σ 0.000100.

[Журнал повторов](../../../predictions.jsonl)
