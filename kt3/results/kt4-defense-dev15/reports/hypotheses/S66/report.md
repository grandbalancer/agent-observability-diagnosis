# Диагностика сбоя агента

- Разбор `60b1df5968e84b9b84c28e7aedd779b7`
- Трейс `2530e91ad77b4377a3b3d2d9c669f512`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `parse_query`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_076`, фильтры `{'source_type': 'url'}`.

В этом режиме подстановки не выполняются.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | fail | Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе. `parse_query.input.query`, `parse_query.output.search_text`, `search_documents.output.results`, `parse_query.input`, `parse_query.output`, `search_documents.input`, `search_documents.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Запусков агента 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S66.json)

- `parse_query.input.query` из `/trace/spans/parse_query/input/query` (SHA-256 `c9094f8ab2aa71520b22d6e7c3854d022369624721af6d98aae0f19e7399e7f6`)
- `parse_query.output.search_text` из `/trace/spans/parse_query/output/search_text` (SHA-256 `d3d0fb09e07f84f66ec40438c946824bff9e4fdf33c84e6933306ccfcfacd6fe`)
- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `parse_query.input` из `/trace/spans/parse_query/input` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `5650f78173f51c7e3eba550ccdeaac33df30bf364dc2099fd70672d4cf26117c`)
- `search_documents.input` из `/trace/spans/search_documents/input` (SHA-256 `95f5e9215bf823bc4a101465b5bedb83f553c9a113deb31dafd6a2085a319cb3`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `514b5c897af38008bf2028e5ad85f72cdf8e20916d6cc4be0e60e4a4779fc2c1`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | model / parse_query / probable | 1829.78 | 0.000826 |
| 2 | model / parse_query / probable | 2103.17 | 0.000866 |
| 3 | model / parse_query / probable | 1460.78 | 0.000556 |
| Консенсус | model / parse_query / probable | 5393.73 | 0.002248 |

Один запуск, мс: среднее 1797.910278, min–max 1460.783083–2103.170459, σ 263.219826.

Один запуск, USD: среднее 0.000749, min–max 0.000556–0.000866, σ 0.000138.

[Журнал повторов](../../../predictions.jsonl)
