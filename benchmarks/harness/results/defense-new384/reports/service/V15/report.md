# Диагностика сбоя агента

- Разбор `933d366d6447429b8fcb2fe17b538ab5`
- Трейс `8729153f65b546fd8ae760850185464b`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | Фрагмент выдачи не встретился ни на одной странице указанного документа. `doc_065` в источнике есть, в индексе есть, в выдаче ранжирования есть. Слова после нормализации `ros`, `виртуального`, `домашнее`, `задание`, `курьера`, `четырёх`. Фрагмент `c205d0a60090`, нет совпадений на 1 стр.. `search_documents.output.results[doc_065].snippet`, `source:doc_065`, `source:doc_065.excerpt`, `search_documents.output.results`, `trace.metadata.user_id` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.018 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V15.json)

- `search_documents.output.results[doc_065].snippet` из `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `71b899daa285020a5d959c45e835b8cdd0fa1d09d5b28ac395c43bfe86c4497e`)
- `source:doc_065` из `/source_manifest/doc_065` (SHA-256 `892c8d07e2123ea6dc1f4176c5e57aa685286678b6e7061e966953d4818e9044`)
- `source:doc_065.excerpt` из `/source_manifest/doc_065/excerpt` (SHA-256 `50e5fd7cc50685e7d9d911c3ebaf4b29d42aacd34e33b83ddce6a1c1d570ea39`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `3cd5105c0e5c09407a302101f4f6d5feb24daa813afd7f64f7df3c32b94893df`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `185508bb1c1a08b8cfb424f0758f2eaf984c58a9f2fda0cf398fd7454e5ee825`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `41bad64331340ebb778793799d9f6d54d835fc892e8bf0d289b5e749ee92755e`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `ea49e150a58d049d45619ab2c5d72c0730586447d0685645b83d0cfbc88d7f27`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f9f8609dbad5c6773e39368063bc4f97574cbbb4d82b58bb5e4b971dacb3917b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cca8c73c07adc374777af08d71fd24cb2cc297ee7ae70332fcae2b6a11d8fbe0`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `01ec57517f448bd6bf04092739480141440e0a7bca84d8e74ddb4507e83e4c83`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1837.42 | 0.000878 |
| 2 | tool / search_documents / confirmed | 2906.11 | 0.000898 |
| 3 | tool / search_documents / confirmed | 1241.85 | 0.000558 |
| Консенсус | tool / search_documents / confirmed | 5985.38 | 0.002334 |

Один запуск, мс: среднее 1995.125403, min–max 1241.853916–2906.105709, σ 688.518972.

Один запуск, USD: среднее 0.000778, min–max 0.000558–0.000898, σ 0.000156.

[Журнал повторов](../../../predictions.jsonl)
