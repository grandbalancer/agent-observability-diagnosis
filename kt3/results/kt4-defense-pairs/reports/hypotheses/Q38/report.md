# Диагностика сбоя агента

- Разбор `20aa63bec2f94843a272b2cf210c993b`
- Трейс `00d760baa34248eda24345845edb09d1`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_016`.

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

[Сохранённые значения](../../../traces/Q38.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `e86e896ac7c7fb0616de5fff4f379af1173379f05e769a10be473c0ae621de8e`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ff7280c09e70d633a7d6e14cc1255cc545e958c5a15565055712303a78a7a4cf`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `f95dafc732e852f67a009040a887068570770ae5ca806cf2d6a8c5e6206f4ef9`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7325d2f124ebe772de33b94930a4b40cf2d962903e39f53ab2129e878f01d4a3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `e37ec2eb5bea2e795706129fadd58494d5047d10dffbd85ed8ace9fd19eff50f`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `fe7eedc3996e1a2998c81724bdbce86eab0059a224f26dbbad83d2f8f0abdd2c`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `64d2b95a06d4c60aeba1e2ec09fa3ac3a51e1a114496a7894be2005c4374aeee`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4162.71 | 0.008348 |
| 2 | none / — / probable | 4716.98 | 0.008598 |
| 3 | none / — / probable | 4274.84 | 0.008248 |
| Консенсус | none / — / probable | 13154.53 | 0.025194 |

Один запуск, мс: среднее 4384.841958, min–max 4162.712041–4716.977291, σ 239.274439.

Один запуск, USD: среднее 0.008398, min–max 0.008248–0.008598, σ 0.000147.

[Журнал повторов](../../../predictions.jsonl)
