# Диагностика сбоя агента

- Разбор `a3293b307922400e81e0a75758d9ac27`
- Трейс `8ad5e1b889f64e7ea72ecc9a9f976126`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, документы `doc_046`.

Источник не подтвердил `filters.format`, `filters.source_type`.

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

[Сохранённые значения](../../../traces/Q04.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `ef247cfe6ab1b7a9b642ba0a0a0ea3cc44551af735b6a2c82546edd745d3f3b5`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `c3aa2d1bf91dea0a81759324844c9383c8f32cbd849ed83e992268c06242be08`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `d68f13431a55866c0f78d4c5ba6839db4033aae2dc15a3c6bf9f1c469d69a485`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `cb4216e561e531a79903edcfa27bc26f70b45ad9d0450580facce16e86ff723f`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `14bb5d6fd427612ba80243f6a7a6da5c56b360721963263b23d21bfc166dd494`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `ff7331f093dc7cfae145d822d0ae14bd07d9b4a8fa8b60582e191a2bb77adf1e`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `d3fd52d39271a5bd16f5a4a99498216e6013baa6c9f8aa4778551747526102a9`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 3781.72 | 0.008100 |
| 2 | none / — / probable | 3754.84 | 0.008090 |
| 3 | none / — / probable | 3258.86 | 0.007980 |
| Консенсус | none / — / probable | 10795.43 | 0.024170 |

Один запуск, мс: среднее 3598.476125, min–max 3258.864916–3781.719500, σ 240.391907.

Один запуск, USD: среднее 0.008057, min–max 0.007980–0.008100, σ 0.000054.

[Журнал повторов](../../../predictions.jsonl)
