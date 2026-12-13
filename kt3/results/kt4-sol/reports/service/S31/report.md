# Диагностика сбоя агента

- Разбор `fc3badddbd3d401d868a51b61e74dd7a`
- Трейс `f43664422a624818add524eec6a09d20`
- Статус подтверждено (`confirmed`)
- Вид сбоя `tool`
- Корневой шаг `search_documents`
- Остановка `completed`

Эталон итога — явные ограничения запроса; фильтры `{'format': 'pdf'}`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_parse_prompt.output` |
| `parse_query` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `parse_query.output` |
| `search_documents.rank` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `search_documents.rank.output` |
| `search_documents` | fail | База получила другие аргументы, чем поисковый инструмент. `search_documents.input`, `search_documents.db.query.input`, `search_documents.output.results`, `index:uploaded_at=2026-10-15` |
| `build_answer_prompt` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `build_answer_prompt.output` |
| `compose_answer` | ok | Наблюдаемый выход прошёл применимые проверки контракта этого шага. `compose_answer.output` |

## Повторы

Попытки запуска агента — 6.

План — до 12 попыток, 0.120 с, 0.00000 USD. Факт — 6 попыток, 0.004 с, 0.00000 USD.

Основной план — 6, резерв на ретраи — 6.
| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents | 3 | 3 | 3 | 0/3 |

Точные подстановки — в журнале, analysis_id `fc3badddbd3d401d868a51b61e74dd7a`, поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/S31.json)

- `search_documents.input` — `/trace/spans/search_documents/input` (SHA-256 `cb41d24770650402c42eaddfadef7484f31146588a96850736051fe1c44cee15`)
- `search_documents.db.query.input` — `/trace/spans/search_documents/metadata/db/query/input` (SHA-256 `d2d8d9779ee1e817ef6d6228949b4ed127bc5aa7ed6a1419dbb457ec034b2b32`)
- `search_documents.output.results` — `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `index:uploaded_at=2026-10-15` — `/lookups/index_by_date/2026-10-15` (SHA-256 `c1605002b07d29f6888ce302f021184de8f667dab4ba6da52fa64e9fe533dd57`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `af713747723faa0fd92465914436df8b92dcfb1a4cafc3ed84e39d8358704c75`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `d96063b9948c236dbc1856d7be3885f93cf77e59bb279b4ddbb8cb0bddc19231`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | tool / search_documents / confirmed | 1533.55 | 0.000594 |
| 2 | tool / search_documents / confirmed | 1508.84 | 0.000594 |
| 3 | tool / search_documents / confirmed | 1550.39 | 0.000594 |
| Консенсус | tool / search_documents / confirmed | 4592.79 | 0.001782 |

Один запуск, мс: среднее 1530.929194, min–max 1508.839000–1550.394292, σ 17.066125.

Один запуск, USD: среднее 0.000594, min–max 0.000594–0.000594, σ 0.000000.

[Журнал повторов](../../../predictions.jsonl)
