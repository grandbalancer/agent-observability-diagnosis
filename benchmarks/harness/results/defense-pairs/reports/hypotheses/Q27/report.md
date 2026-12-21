# Диагностика сбоя агента

- Разбор `5906d14b54ce41568760b70659f78332`
- Трейс `d416193ed15449f6a65c734143d8bb8e`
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
| 1 | prompt / build_answer_prompt / probable | 1827.25 | 0.000958 |
| 2 | prompt / build_answer_prompt / probable | 1544.26 | 0.000798 |
| 3 | prompt / build_answer_prompt / probable | 1629.67 | 0.000878 |
| Консенсус | prompt / build_answer_prompt / probable | 5001.18 | 0.002634 |

Один запуск, мс: среднее 1667.060625, min–max 1544.263000–1827.246334, σ 118.513834.

Один запуск, USD: среднее 0.000878, min–max 0.000798–0.000958, σ 0.000065.

[Журнал повторов](../../../predictions.jsonl)
