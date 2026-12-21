# Диагностика сбоя агента

- Разбор `e9daf43f2a38454ba5dac1bd30e9520f`
- Трейс `a0cf8b022bec4a59b61f2178c19c119d`
- Статус подтверждено (`confirmed`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы совпадение по названию и тексту одного файла, документы `doc_028`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса. `parse_query.input.query`, `parse_query.output.filters`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.011 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| parse_query | 3 | 3 | 3 | 0/3 |

Подставили фильтры `{}`, порядок `relevance`.

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S58.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `80646079cb75d5bf52d8f0ae90264d474c250348791d118ee56a5480b02681ab`)
- `parse_query.output.filters` из `/trace/spans/parse_query/output/filters` (SHA-256 `511a5f303f1e9ad3e3ffe9d41c29bea4ae64a00fde93720e3d52ef70ad5a8647`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `eb80f6cd74223df857d757bc35aab5ce62f24a165ab3bf3e0007604d57118cf5`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `e790ba03c0f262f8de86f5dc858a8496b4e136f765575a49a7e134fdc6c71604`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `6310899a9d8057b849fd47424396e8d1606b924f002203adbda8c0d03c663457`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `eb80f6cd74223df857d757bc35aab5ce62f24a165ab3bf3e0007604d57118cf5`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / confirmed | 1720.78 | 0.000860 |
| 2 | model / parse_query / confirmed | 2206.07 | 0.000840 |
| 3 | model / parse_query / confirmed | 2034.18 | 0.000870 |
| Консенсус | model / parse_query / confirmed | 5961.03 | 0.002570 |

Один запуск, мс: среднее 1987.008347, min–max 1720.778125–2206.066541, σ 200.906466.

Один запуск, USD: среднее 0.000857, min–max 0.000840–0.000870, σ 0.000012.

[Журнал повторов](../../../predictions.jsonl)
