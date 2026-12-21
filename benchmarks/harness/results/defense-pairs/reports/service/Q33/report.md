# Диагностика сбоя агента

- Разбор `e00a93ade60f43fa90ebe7d7778a8978`
- Трейс `354cfe928bd444e6b80cfced141e73ed`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_076`, фильтры `{'format': 'html', 'source_type': 'url', 'filename': '076_miniaudio_manual.html'}`.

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

[Сохранённые значения](../../../traces/Q33.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `7a74aafd3ab43d57ae2d0c7d83362d83047740b5c624b2e1eaf938231d7990cb`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `ffe138a5f41a1b85514a7e0148cf8f7ad1cd6eae9f5225b86fa2425848a5d7fc`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5f609801a00ed7094065de3dc10ec069ad35fa3121242ac3e514698ec26364cb`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `06ddfd9dbfb65a561bcd27bd6d0a77c4239ad752fd9886955723954f4301cf99`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `c0c62e1d88ba1ddf8876614d6783e123b97aa8d1970dea47a043ae4db3d42fd1`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `bb5fd26ecd199c1f469d1b8dc810fe5a4bdf2f23ad1e30fd3ee164479ea5ebad`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `2fdcda46c887a48d54f13ad41cb4c0d319bbedd2adbada643bd9cc6846296ea5`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 4511.72 | 0.008136 |
| 2 | none / — / probable | 3090.24 | 0.007976 |
| 3 | none / — / probable | 4187.68 | 0.008116 |
| Консенсус | none / — / probable | 11789.64 | 0.024228 |

Один запуск, мс: среднее 3929.878361, min–max 3090.235708–4511.716166, σ 608.275802.

Один запуск, USD: среднее 0.008076, min–max 0.007976–0.008136, σ 0.000071.

[Журнал повторов](../../../predictions.jsonl)
