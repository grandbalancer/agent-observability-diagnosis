# Диагностика сбоя агента

- Разбор `675ad751687a422180fd4b88f3e89b1e`
- Трейс `db984ede32fc413a936a1b6acc02242b`
- Статус не определено (`unresolved`)
- Вид сбоя `не определён`
- Корневой шаг `не выбран`
- Остановка `completed`

По шагам нарушений не видно. Для проверки итога нужен эталон.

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

[Сохранённые значения](../../../traces/V09.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `0d91d097c4f381ebb4e168f11103c112c8ecce71a95701fb028d0a922cc1923d`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `efbe9e9a5a3d1a7987ac0f666a941f12f2c93c2a934bd3b84f23f74f60601057`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `480890cff36d4210851d5dd308b8780d0d275d47670df5fedd69c7317ee74738`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `66d68dada096824e25cbeef022d94744366b1bcbd12db7e3f7a6e667dd5fdd3d`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `152ece92baadd328f18094e833d4ad9b954ac5d6e342dab3dbe18c454f2f6d5a`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `376e2fbe0512e158f0a91fdeb1c9649af9c4a2269b94998c96183957980b4fb8`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ce2d2ff5cd66b8ef84b39aa232e2541f0596c693b61bd4b88098b89425ab868f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | — / — / unresolved | 42.27 | 0.000000 |
| 2 | — / — / unresolved | 16.14 | 0.000000 |
| 3 | — / — / unresolved | 32.57 | 0.000000 |
| Консенсус | — / — / unresolved | 90.98 | 0.000000 |

Один запуск, мс: среднее 30.325236, min–max 16.141042–42.265833, σ 10.782748.

Один запуск, USD: среднее 0.000000, min–max 0.000000–0.000000, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
