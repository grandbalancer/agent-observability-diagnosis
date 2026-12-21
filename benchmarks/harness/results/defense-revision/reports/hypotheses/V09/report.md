# Диагностика сбоя агента

- Разбор `7d0445e9c4894d0abe33a3bd0efcdce3`
- Трейс `e0fd5bfde4934003bf1937cd62527c5a`
- Статус вероятно (`probable`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. Системная часть промпта ответа расходится с закреплённым шаблоном. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data`, `search_documents.output.results[doc_049].snippet`, `build_answer_prompt.output.system`, `git:prompts/answer.md` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/V09.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `0d91d097c4f381ebb4e168f11103c112c8ecce71a95701fb028d0a922cc1923d`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `376e2fbe0512e158f0a91fdeb1c9649af9c4a2269b94998c96183957980b4fb8`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `152ece92baadd328f18094e833d4ad9b954ac5d6e342dab3dbe18c454f2f6d5a`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `b3d2618745763f62fcbc147a316b47c0fa0c69de82759d4d43dbef78d48c5ac7`)
- `search_documents.output.results[doc_049].snippet` из `/trace/spans/search_documents/output/results/0/snippet` (SHA-256 `29b4dd4423181cac9d5f65b385df7708b3229780758d6a69afe5db72685331bc`)
- `build_answer_prompt.output.system` из `/trace/spans/build_answer_prompt/output/system` (SHA-256 `77a29c433d77d2f52f4633bec8eadae0e918c7b697e536799a2723d0bbd87e74`)
- `git:prompts/answer.md` из `/code_reference/answer_template` (SHA-256 `e4ba0cc841d812bc0c9b51d303f3026c61cfb1a44616770779c02435fe833070`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `efbe9e9a5a3d1a7987ac0f666a941f12f2c93c2a934bd3b84f23f74f60601057`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `480890cff36d4210851d5dd308b8780d0d275d47670df5fedd69c7317ee74738`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `66d68dada096824e25cbeef022d94744366b1bcbd12db7e3f7a6e667dd5fdd3d`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ce2d2ff5cd66b8ef84b39aa232e2541f0596c693b61bd4b88098b89425ab868f`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / probable | 1125.80 | 0.000592 |
| 2 | prompt / build_answer_prompt / probable | 1973.29 | 0.001022 |
| 3 | prompt / build_answer_prompt / probable | 1721.44 | 0.000932 |
| Консенсус | prompt / build_answer_prompt / probable | 4820.53 | 0.002546 |

Один запуск, мс: среднее 1606.843125, min–max 1125.798791–1973.291500, σ 355.349732.

Один запуск, USD: среднее 0.000849, min–max 0.000592–0.001022, σ 0.000185.

[Журнал повторов](../../../predictions.jsonl)
