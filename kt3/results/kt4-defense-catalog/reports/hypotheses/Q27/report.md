# Диагностика сбоя агента

- Разбор `bf0bfe94e9354b4f9af091cb37e93e57`
- Трейс `efce9fbfb1d24832802b8a25467a9c13`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | В промпте ответа потерялся флаг дополнительных результатов. `search_documents.output.has_more`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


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
| 1 | prompt / build_answer_prompt / probable | 2034.83 | 0.000988 |
| 2 | prompt / build_answer_prompt / probable | 1690.42 | 0.000898 |
| 3 | prompt / build_answer_prompt / probable | 2050.33 | 0.000858 |
| Консенсус | prompt / build_answer_prompt / probable | 5775.59 | 0.002744 |

Один запуск, мс: среднее 1925.197125, min–max 1690.422208–2050.334834, σ 166.131499.

Один запуск, USD: среднее 0.000915, min–max 0.000858–0.000988, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
