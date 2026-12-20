# Диагностика сбоя агента

- Разбор `909d31a9c80c4fb594d880cdd5867727`
- Трейс `59acdf0fa4ec422b98326ed1d8b71237`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_parse_prompt`
- Остановка `completed`

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | fail | Версия или текст шаблона расходится с закреплённым шаблоном. `build_parse_prompt.metadata.prompt_version`, `build_parse_prompt.output`, `git:prompts/parse.md` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 3.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 3 попыток, 0.012 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_parse_prompt | 3 | 3 | 0 | 0/0 |

## Ссылки на доказательства

[Сохранённые значения](../../../traces/H06.json)

- `build_parse_prompt.metadata.prompt_version` — `/trace/spans/build_parse_prompt/metadata/prompt_version` (SHA-256 `606bee3a218cb2c6a8c3f448aaa2522d5db2bbbb8587ef325d2dbf1f4bf9d703`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `08ca6a0340a9e090a05712f4e8e9ba42f684e2fe0263e71f9b3532daaf01393f`)
- `git:prompts/parse.md` — `/code_reference/parse_template` (SHA-256 `aa0b3540893fb04ab629cecefba7ca7e5d5870b6ccb085d9f7a502c7ffd7b564`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `9e986f2b727255a1d8355fb7528d00e298118cb12ed1c65e33887ea79fa3168a`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `c3881d0b7245d91baf168f37fb74a5fd1f4971d15dfa9a5251438e8c32e67bbf`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `cd1b0c69655aab57b2661cd6384f8e8cbadbf4efc752fee5fafd4df5db4806ad`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `85696f433ee5779983baea30c3f9c6e3dc7525e280f1fde5dd94a8555ceadd8b`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `93f4a68b091d8234844189d92e3a7c44c337322fccc7b4c801415ead5ba8c93d`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_parse_prompt / probable | 2278.86 | 0.000602 |
| 2 | prompt / build_parse_prompt / probable | 1880.87 | 0.000602 |
| 3 | prompt / build_parse_prompt / probable | 1984.35 | 0.000602 |
| Консенсус | prompt / build_parse_prompt / probable | 6144.08 | 0.001806 |

Один запуск, мс: среднее 2048.026556, min–max 1880.868750–2278.863084, σ 168.604285.

Один запуск, USD: среднее 0.000602, min–max 0.000602–0.000602, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
