# Диагностика сбоя агента

- Разбор `4ff8b0a50ca543b59aa58a484fffd4cd`
- Трейс `11379f3b8fec409dab4456cc29455d2b`
- Статус вероятно (`probable`)
- Вид сбоя `model`
- Корневой шаг `compose_answer`
- Остановка `completed`

B0 выдаёт диагноз по чек-листу. Повторы и подстановка эталона доступны в системе.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | ok | `build_answer_prompt.output` |
| `compose_answer` | fail | Ответ показал неизвестные документы или потерял флаг дополнительных результатов. `build_answer_prompt.output`, `compose_answer.output` |

## Повторы

Попытки запуска агента — 0.


## Ссылки на доказательства

[Сохранённые значения](../../../traces/S14.json)

- `build_answer_prompt.output` — `/trace/spans/build_answer_prompt/output` (SHA-256 `319169a808261aa320807bc9941cd5b0d313a1b9e517925c3911386c0e2e5482`)
- `compose_answer.output` — `/trace/spans/compose_answer/output` (SHA-256 `cb58531efdeb44004c38589d36e53418481f309b93cae96bd89c071210efa418`)
- `build_parse_prompt.output` — `/trace/spans/build_parse_prompt/output` (SHA-256 `76724877b284dc69c5246d5b0573f579223ccd2896f9cabde76e94ef62bad9da`)
- `parse_query.output` — `/trace/spans/parse_query/output` (SHA-256 `5d0f92897194c006bea12e0cb912758e23ba58eaa2b4afe810cc5f64d423a222`)
- `search_documents.rank.output` — `/trace/spans/search_documents.rank/output` (SHA-256 `a5e46a5eacd4932fef8ebe9c97c4fac416970efea3c65e7866cd8cfe3e872e19`)
- `search_documents.output` — `/trace/spans/search_documents/output` (SHA-256 `63e9142524964b0c9588a2f08e85d0d1f35e9bd7088b0ec4f6ab1c856abedf63`)

[Журнал повторов](../../../predictions.jsonl)
