# Диагностика сбоя агента

- Разбор `86b01b1314764342bcd5af3c63d26532`
- Трейс `420bbea52e2143cf87606a572294e6fd`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | До промпта ответа дошла только часть выдачи. Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `build_answer_prompt.output.data`, `search_documents.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.014 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V46.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `f30623a6b5f25e834bfc14704d4d5952340bbd930772ee70a137c95bd784ba91`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `cb7037188ffc8ea221cdcf106b587f5abdc4d91e28e300c0b07dc637d49734f4`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `dae492b34564c7cc4fd09bbef374a3b5b35a475667f7badaa033840acfe101d3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `db67e229340ba5eae229cc39431eef96b3fd7f1c3eb537e418467105527520c3`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `be5799d40c9e24f9643e0c731361019a5834fc3edd2f7457dbf159d47ccfcf0e`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `9402eaa680f979fe1354b1ce81157f4cce984b16e41e0e0fabfcfac2450da956`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f4f908d6816b96d1ff5b6071bca355a17c50a4ac0a0f52f022545a86cd6c7067`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `1720d2a0ecac55f7f7720eacb4f89b98f79748eb0206fe67bfebb988ff1530d7`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1531.30 | 0.000766 |
| 2 | prompt / build_answer_prompt / confirmed | 1958.36 | 0.000936 |
| 3 | prompt / build_answer_prompt / confirmed | 1571.40 | 0.000776 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5061.06 | 0.002478 |

Один запуск, мс: среднее 1687.018361, min–max 1531.295458–1958.363458, σ 192.567110.

Один запуск, USD: среднее 0.000826, min–max 0.000766–0.000936, σ 0.000078.

[Журнал повторов](../../../predictions.jsonl)
