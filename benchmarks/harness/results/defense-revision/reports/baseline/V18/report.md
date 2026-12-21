# Диагностика сбоя агента

- Разбор `da8011d7879740a9aee0a52da2f58099`
- Трейс `15c0b2a6f5354cc1b9cb626f807db29f`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

Для сверки использованы явные ограничения запроса, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/V18.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `931c0cb1e43854f95cf8786d18662611a60abebbe32d89f520b89399030e170b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `975ba0f36cc52d90500b4ce1ecbb2abe212e1a3d82d6822da28ad43635a33e67`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a986040ff634f608b68b063870095af824d8a5b0dace17ad4fcdbeec60aa1cb5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `9c70909f4350a1e542fceaabb7cb88b25f60f73228f7908042ef8c258e328ccc`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f68caeaa59d3c3f014cb9bc3c4b7402d7c28708ccacf5324b00ba19248c82199`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7cad9c02da7a939bc8f2cd9eb5343c9a3f35c53ddba0032eff859d7d668e752`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `c394b017116ee69829018517b61036e17d9a7f80965c774ce5d7c75bdbfeed24`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 10.29 | 0.000000 |
| 2 | — / — / unresolved | 10.13 | 0.000000 |
| 3 | — / — / unresolved | 10.80 | 0.000000 |
| Консенсус | — / — / unresolved | 31.21 | 0.000000 |

Один запуск, мс: среднее 10.403750, min–max 10.127667–10.798583, σ 0.286482.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
