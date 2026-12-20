# Диагностика сбоя агента

- Разбор `e0befeb331304f298be092f7d9b6a162`
- Трейс `0a682d246f4f400eafee280fa7aed7c4`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_028`.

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

[Сохранённые значения](../../../traces/S73.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `c957ac1dc74e95f81140783122595a2624ba147928ba2edd19f809c5e630a98e`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `eb80f6cd74223df857d757bc35aab5ce62f24a165ab3bf3e0007604d57118cf5`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `fcd119b2c0616c913cabcd50e2035f23be31d1fc0c2948946b8660d0f025be15`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `7c35a5dd703d2774f9525ca263c5b71ff7790daaeacd9e4c99eba3692ce41425`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `aeb5c20145b6e946fc010ff27ee7d2f70a0692290109297199f93a25b988cfe0`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `f70fa41534524cc13293f22aa831faf47e631f4ad95d413e9cabcbb6dfcf7838`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `632a630b45cc3262aadec68612bea1ff8839a82fb7202159fc12fc41062d11d5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 5518.54 | 0.007784 |
| 2 | none / — / probable | 3950.86 | 0.007864 |
| 3 | none / — / probable | 3981.55 | 0.007954 |
| Консенсус | none / — / probable | 13450.94 | 0.023602 |

Один запуск, мс: среднее 4483.647986, min–max 3950.855458–5518.539792, σ 731.886287.

Один запуск, USD: среднее 0.007867, min–max 0.007784–0.007954, σ 0.000069.

[Журнал повторов](../../../predictions.jsonl)
