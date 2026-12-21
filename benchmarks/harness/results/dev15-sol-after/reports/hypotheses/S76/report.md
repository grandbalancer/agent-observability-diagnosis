# Диагностика сбоя агента

- Разбор `31c1ca0cf79d46a4b6bee83acf966a6d`
- Трейс `b325ea59d23246eaad2e111dcdfaab47`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден: итог совпал с эталоном.

Эталон итога — предложение модели, принятое после проверки по источнику; действие `search`; фильтры `{'doc_type': 'seminar', 'content_date': {'gte': '2026-04-25', 'lt': '2026-04-26', 'event': 'seminar_date'}}`.

Отклонено при проверке по источнику — `doc_ids.doc_004`.

Для подтверждения требуются доступные данные и завершённые повторы по порогам К3.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.output` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S76.json)

- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `f0e2b2ed7f3a3b3b1929b97a07d7f54abdf4933e6c70673dd538e53bca2aefcb`)
- `source:owner=user_a` — `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `7cdea6dc8e56e543ab4c368c72ed2c5e6d2cff6a5b3c348e31dfc0ca668aa2cb`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `0ebd873aca32ef9455abb1af54ef8bfe1b0133e26dd2eef1b8b2852dae93219e`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `3a469041f9f5f12ccc0b5572bd7ecfbf477dfb42af52a23c3caa9d02b1b9ead6`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `9fe1f4090bea4d8dd7a5ea39e14bba6f1af8faa12a85ff04c4daf832bf897a54`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `8697d6e6c3db6412e417d41dee6a1f512720adb19f47d1f1ea53af61f0cd963a`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `9cbd8eb46b75ef29a4ef5fb8f87387cecce30b7537de718a8808731b9aa6a714`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 12178.34 | 0.009770 |
| 2 | none / — / probable | 8269.47 | 0.008550 |
| 3 | none / — / probable | 7144.42 | 0.008260 |
| Консенсус | none / — / probable | 27592.23 | 0.026580 |

Один запуск, мс: среднее 9197.408944, min–max 7144.416791–12178.341792, σ 2157.298570.

Один запуск, USD: среднее 0.008860, min–max 0.008260–0.009770, σ 0.000654.

[Журнал повторов](../../../predictions.jsonl)
