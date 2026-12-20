# Диагностика сбоя агента

- Разбор `5e7c96cd4355466a949f891b2f0284af`
- Трейс `d3a987fab5c94eec84d105126a8ca1df`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_063`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. `doc_063` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `matrix`. Фрагмент `8d6636962c1b`, страница 1. `search_documents.output.results[doc_063].source`, `source:doc_063`, `source:doc_063.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.006 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S63.json)

- `search_documents.output.results[doc_063].source` из `/trace/spans/search_documents/output/results/0/source` (SHA-256 `bda22e35b8d5c9b7917ef9b5441dbcd5b33a0ee24f75fd8e943c27f6d48a88e0`)
- `source:doc_063` из `/source_manifest/doc_063` (SHA-256 `8a454169303c77a811d52fc466c902c25c9338308ebc0dccb7d0e82a1436e1b4`)
- `source:doc_063.path` из `/source_manifest/doc_063/path` (SHA-256 `8b0dc1d365883c4e1bb6035eeb4f08ef505ab3ace50504283d37b77e34e537f4`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `b9d866390d2801a5ad61471b72647f4ba3d893a67691a23d8afd6ded917ed7ce`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `6252998404799da9ec7f33b1a914875defd2562910cb7fc6dd404333df9242fc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `d291721114213bd9b1b62efd005826152ed7a1ac35206ddd6232529ce53459cb`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7f15974f7c62110953538ea8e8eba91d9489dd6e99165353419ad849f418f2a1`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c185b8645def531c9c9c9315e6957058688b6639f72c86f80c3736c485cd5563`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `971b859ad55a008e47088a27e495bfb1f9d9a88eb823b00f68b4177859f8a230`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `054030e92762bcd95d98ede7db8d200461bfeb2db0e1b6adcfba2117c871a9cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1170.92 | 0.000566 |
| 2 | tool / search_documents / confirmed | 2068.72 | 0.001026 |
| 3 | tool / search_documents / confirmed | 1770.89 | 0.000926 |
| Консенсус | tool / search_documents / confirmed | 5010.52 | 0.002518 |

Один запуск, мс: среднее 1670.173375, min–max 1170.917917–2068.715542, σ 373.378735.

Один запуск, USD: среднее 0.000839, min–max 0.000566–0.001026, σ 0.000198.

[Журнал повторов](../../../predictions.jsonl)
