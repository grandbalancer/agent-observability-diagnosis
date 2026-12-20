# Диагностика сбоя агента

- Разбор `89d9c792e52845ad9a7ab23614784ad0`
- Трейс `88e3d53b7fad4a5997a64dff92ac9598`
- Статус подтверждено (`confirmed`)
- Вид сбоя `retrieval`
- Корневой шаг `search_documents.rank`
- Остановка `completed`

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | fail | В ранжировании пропущен подходящий документ из источника. `doc_048` в источнике есть, в индексе есть, в выдаче ранжирования нет. `search_documents.output.results`, `search_documents.rank.output.doc_ids`, `source:doc_048`, `index:doc_048`, `index:idx-2026-10-23-a`, `search_documents.input.filters`, `trace.metadata.user_id`, `session.query`, `request.complaint` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | ok | `compose_answer.output` |

## Повторы

Попыток 6 из 12, 0.004 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| search_documents.rank | 3 | 3 | 3 | 0/3 |

В ранжирование подставили `['doc_048']` (count=1).

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V45.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `search_documents.rank.output.doc_ids` из `/trace/spans/search_documents.rank/output/doc_ids` (SHA-256 `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`)
- `source:doc_048` из `/source_manifest/doc_048` (SHA-256 `2657c24d8b98e455d39aa5019289232f8f7f51db6135beac95d74a3022d08604`)
- `index:doc_048` из `/index_snapshot/doc_048` (SHA-256 `92370872202b0cd594560aebde8feb24409e0b649fa2cd84d8b2b59f29416190`)
- `index:idx-2026-10-23-a` из `/index_snapshot` (SHA-256 `6daf5a2dc460334a5c22f5e9bbe38f73ba557703bbc0803e7d18c19cc31fbaa1`)
- `search_documents.input.filters` из `/trace/spans/search_documents/input/filters` (SHA-256 `96ca60e244ee593534f39a2cd359ab390e343c7465476ff3dd44a3ddb5e52e26`)
- `trace.metadata.user_id` из `/trace/metadata/user_id` (SHA-256 `35df18194b4dcaba0e058b8f435ce1018879b548e1b224b9a46a61cca29f594e`)
- `session.query` из `/trace/session/query` (SHA-256 `a7c9ac8b24c0ab78b0e4246ad32ed4a99c29e07579e8929b572c50ebd3680702`)
- `request.complaint` из `/request/complaint` (SHA-256 `eabc7b39c5d04f3b001f666304c867f468d42341dc0651a6f529edd6c761489a`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `47d8726a5adda607b40d44a8623221697a897e1d2fe2cb94d65c8ffb01fb3e9d`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `7bc72ba497e1a7520ce81d0bc06dc935fa53a077e6705a42d9f5c229bf993bba`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `fba9a9128a17c4356c553826fdb4421144f2793e63357a545281f4f1d1592e5c`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `f37ebe5c0663783c82f1e9637d00c50a19c68b10dbb06520a28d52e001152394`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `a7eeb46eec9f52498ea31f2ceed505a47e74443d551f900e6162c3e697c4ebbb`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | retrieval / search_documents.rank / confirmed | 1738.02 | 0.000760 |
| 2 | retrieval / search_documents.rank / confirmed | 2319.06 | 0.000890 |
| 3 | retrieval / search_documents.rank / confirmed | 1683.73 | 0.000830 |
| Консенсус | retrieval / search_documents.rank / confirmed | 5740.81 | 0.002480 |

Один запуск, мс: среднее 1913.602264, min–max 1683.726708–2319.055458, σ 287.554384.

Один запуск, USD: среднее 0.000827, min–max 0.000760–0.000890, σ 0.000053.

[Журнал повторов](../../../predictions.jsonl)
