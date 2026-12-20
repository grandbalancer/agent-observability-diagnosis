# Диагностика сбоя агента

- Разбор `c878274625c64b33bc00be11de8a0b35`
- Трейс `be503812e2e24906aba1e4a1378a5c59`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; документы `doc_059`; фильтры `{'format': 'pdf'}`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S70.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `1762a440ea88cb556071b1b85b60671bb4a57bf6532f259fc03f2dd48fd83ddd`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `97f4fa2d5143e5ad5bb7de9f9b00fd0205f0f2c5ba20b2131f9e52d2778500be`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `d0cb52458b014bb6ad879c9975168c521331e941d6980734fb4478c777238c11`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `404c266c2b722b84380542c3d17288eeca7dc042c5e1a514f05a18caaf029c65`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `4834e3055431285c9c62f2e100d9c8a2179a683f1149e999b381f67515ec9505`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `6415d30ff8aa93922356d1d95a13bb12bdeb7d758744861900b2659b3692b4f5`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `a565fc2db223bcab8418fc525766e2f7d505527619a8cf7446ca10e171647dd7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3710.68 | 0.007498 |
| 2 | none / — / probable | 3479.67 | 0.007498 |
| 3 | none / — / probable | 4277.59 | 0.007498 |
| Консенсус | none / — / probable | 11467.94 | 0.022494 |

Один запуск, мс: среднее 3822.646528, min–max 3479.665709–4277.594375, σ 335.236236.

Один запуск, USD: среднее 0.007498, min–max 0.007498–0.007498, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
