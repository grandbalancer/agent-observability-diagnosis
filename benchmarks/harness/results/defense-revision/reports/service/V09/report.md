# Диагностика сбоя агента

- Разбор `550ba25d782c4482999ea1ac06db9755`
- Трейс `e0fd5bfde4934003bf1937cd62527c5a`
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
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. Системная часть промпта ответа расходится с закреплённым шаблоном. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data`, `search_documents.output.results[doc_049].snippet`, `build_answer_prompt.output.system`, `git:prompts/answer.md` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.006 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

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
| 1 | prompt / build_answer_prompt / confirmed | 1751.75 | 0.000862 |
| 2 | prompt / build_answer_prompt / confirmed | 1787.58 | 0.000872 |
| 3 | prompt / build_answer_prompt / confirmed | 1985.90 | 0.001032 |
| Консенсус | prompt / build_answer_prompt / confirmed | 5525.22 | 0.002766 |

Один запуск, мс: среднее 1841.741653, min–max 1751.749375–1985.898375, σ 102.978246.

Один запуск, USD: среднее 0.000922, min–max 0.000862–0.001032, σ 0.000078.

[Журнал повторов](../../../predictions.jsonl)
