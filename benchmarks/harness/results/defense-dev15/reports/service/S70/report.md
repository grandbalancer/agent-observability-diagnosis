# Диагностика сбоя агента

- Разбор `b62e4c3e501241079b0d888fe389ab11`
- Трейс `9251b63912c846728698a413f8cbe3ec`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_059`, фильтры `{'format': 'pdf'}`.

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

[Сохранённые значения](../../../traces/S70.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `1762a440ea88cb556071b1b85b60671bb4a57bf6532f259fc03f2dd48fd83ddd`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `97f4fa2d5143e5ad5bb7de9f9b00fd0205f0f2c5ba20b2131f9e52d2778500be`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `d0cb52458b014bb6ad879c9975168c521331e941d6980734fb4478c777238c11`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `404c266c2b722b84380542c3d17288eeca7dc042c5e1a514f05a18caaf029c65`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4834e3055431285c9c62f2e100d9c8a2179a683f1149e999b381f67515ec9505`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `6415d30ff8aa93922356d1d95a13bb12bdeb7d758744861900b2659b3692b4f5`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `a565fc2db223bcab8418fc525766e2f7d505527619a8cf7446ca10e171647dd7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6263.10 | 0.009280 |
| 2 | none / — / probable | 4323.84 | 0.008260 |
| 3 | none / — / probable | 5273.18 | 0.008670 |
| Консенсус | none / — / probable | 15860.12 | 0.026210 |

Один запуск, мс: среднее 5286.705958, min–max 4323.837750–6263.097208, σ 791.757103.

Один запуск, USD: среднее 0.008737, min–max 0.008260–0.009280, σ 0.000419.

[Журнал повторов](../../../predictions.jsonl)
