# Диагностика сбоя агента

- Разбор `1b6d1d39b75247abaa2096c9a9e9acd5`
- Трейс `d416193ed15449f6a65c734143d8bb8e`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | В промпте ответа потерялся флаг дополнительных результатов. `search_documents.output.has_more`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.007 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/Q27.json)

- `search_documents.output.has_more` из `/trace/spans/search_documents/output/has_more` (SHA-256 `b5bea41b6c623f7c09f1bf24dcae58ebab3c0cdd90ad966bc43a45b44867e12b`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `1cc5421ad9ef26982b30fe2705ceaba28ff66a1e5257bf4f22d07f85fc9242c4`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4c5328fd8c5590c7ee1298671dfca1af1f630ab3f47bcc476849abba931abee3`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `6e9337c3039aa52babd7abd9683964dfa63c1696074d65b6541e18e0dc2c6618`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `153d77f9f7fc4eaf299241905ed36e8c94d84300930510af0dd9bfa05e6b3974`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0fd96771a2b5f091c00ea8984d3ac0495d2b3418c81ffbd20552ba30389f8ba0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f3d683816a0f20017a04d9d6d062d335a3f317a18ef529ca23d913a26da052c7`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `f416754971c759d33e31af08f9cc53a6423cc9fc70078bbe2ac5c489e9191eec`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 1559.96 | 0.000798 |
| 2 | prompt / build_answer_prompt / confirmed | 1821.00 | 0.000958 |
| 3 | prompt / build_answer_prompt / confirmed | 1833.15 | 0.000938 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5214.11 | 0.002694 |

Один запуск, мс: среднее 1738.035541, min–max 1559.955541–1833.149375, σ 126.019195.

Один запуск, USD: среднее 0.000898, min–max 0.000798–0.000958, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
