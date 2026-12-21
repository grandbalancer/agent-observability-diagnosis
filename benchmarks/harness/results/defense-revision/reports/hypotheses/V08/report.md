# Диагностика сбоя агента

- Разбор `e63b64d4c8614dbdb9838dae93aabb14`
- Трейс `2524827760c445889b830d1e9e2149f9`
- Статус вероятно (`probable`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Для сверки использованы явные ограничения запроса, фильтры `{'source_type': 'url'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | fail | В выдаче повторяется идентификатор документа. `search_documents.output.results` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V08.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `cdf57bbe8515e884ee1caa464a44a6b95a9c3f8ca6dc2c5a8ab2f6f0876f8910`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `a3cdd4850ca06f62e04ab77014a70976788d91866f913c1db55f3dc894d0e924`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0fd96771a2b5f091c00ea8984d3ac0495d2b3418c81ffbd20552ba30389f8ba0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f3d683816a0f20017a04d9d6d062d335a3f317a18ef529ca23d913a26da052c7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `32f303bbdd838a117c80de9f33f0a44497fe9a28a92bc61461dc21069d0c7250`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `13805ddbc061b25100449c35eae728184b5af1c8e65f446e3a94da96102c237c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `4c0f9b08465c71951ee359d9cf5e149deac3eab7e421012af6203fc644d2e4fe`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / probable | 1178.05 | 0.000554 |
| 2 | tool / search_documents / probable | 1160.28 | 0.000554 |
| 3 | tool / search_documents / probable | 1236.11 | 0.000554 |
| Консенсус | tool / search_documents / probable | 3574.44 | 0.001662 |

Один запуск, мс: среднее 1191.480125, min–max 1160.277833–1236.107834, σ 32.380330.

Один запуск, USD: среднее 0.000554, min–max 0.000554–0.000554, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
