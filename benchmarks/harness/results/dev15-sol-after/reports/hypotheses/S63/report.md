# Диагностика сбоя агента

- Разбор `08a24889eb694d31b492385401e33dbe`
- Трейс `2f0ce83630b2439a8f12345b70da0b35`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — файл, названный в жалобе или выбранный по позиции из прошлой выдачи; документы `doc_063`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | Ссылка из выдачи не совпадает с путём этого документа в источнике. doc_063 (источник: есть, снимок: есть, выдача ранжирования: есть). `search_documents.output.results[doc_063].source`, `source:doc_063`, `source:doc_063.path`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S63.json)

- `search_documents.output.results[doc_063].source` — `/trace/spans/search_documents/output/results/0/source` (SHA-256 `bda22e35b8d5c9b7917ef9b5441dbcd5b33a0ee24f75fd8e943c27f6d48a88e0`)
- `source:doc_063` — `/source_manifest/doc_063` (SHA-256 `4bc82be63fff3681a3106cfbd369a0e5319fe9a9d3981b9f7935094e21770e88`)
- `source:doc_063.path` — `/source_manifest/doc_063/path` (SHA-256 `8b0dc1d365883c4e1bb6035eeb4f08ef505ab3ace50504283d37b77e34e537f4`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `b9d866390d2801a5ad61471b72647f4ba3d893a67691a23d8afd6ded917ed7ce`)
- `trace.metadata.user_id` — `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `6252998404799da9ec7f33b1a914875defd2562910cb7fc6dd404333df9242fc`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `d291721114213bd9b1b62efd005826152ed7a1ac35206ddd6232529ce53459cb`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `7f15974f7c62110953538ea8e8eba91d9489dd6e99165353419ad849f418f2a1`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `c185b8645def531c9c9c9315e6957058688b6639f72c86f80c3736c485cd5563`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `971b859ad55a008e47088a27e495bfb1f9d9a88eb823b00f68b4177859f8a230`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `054030e92762bcd95d98ede7db8d200461bfeb2db0e1b6adcfba2117c871a9cc`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1949.91 | 0.000596 |
| 2 | tool / search_documents / probable | 1971.45 | 0.000596 |
| 3 | tool / search_documents / probable | 2239.04 | 0.000596 |
| Консенсус | tool / search_documents / probable | 6160.40 | 0.001788 |

Один запуск, мс: среднее 2053.467084, min–max 1949.911292–2239.039334, σ 131.513702.

Один запуск, USD: среднее 0.000596, min–max 0.000596–0.000596, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
