# Диагностика сбоя агента

- Разбор `b696181e4f14406fb4621d8bb73f9e64`
- Трейс `6ada6a20d37a4acfb08eaba1e092cb6e`
- Статус вероятно (`probable`)
- Вид сбоя `none`
- Корневой шаг `не выбран`
- Остановка `completed`

Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.

Для сверки использованы предложение модели, принятое после проверки по источнику, действие `search`, фильтры `{'source_type': 'url', 'format': 'html'}`.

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

[Сохранённые значения](../../../traces/Q03.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `db2894ca607d60cb8f8e723c9f64e2a88245fc35985e8669a37a4e0aa16621a5`)
- `source:owner=user_a` из `/lookups/source_by_owner/user_a` (SHA-256 `a4f6ed6f6079df0ee86ed044d78388118d8c7fa2cb894b716ed64b1c2d5fd3b0`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `153d77f9f7fc4eaf299241905ed36e8c94d84300930510af0dd9bfa05e6b3974`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `0fd96771a2b5f091c00ea8984d3ac0495d2b3418c81ffbd20552ba30389f8ba0`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `f3d683816a0f20017a04d9d6d062d335a3f317a18ef529ca23d913a26da052c7`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `4c5328fd8c5590c7ee1298671dfca1af1f630ab3f47bcc476849abba931abee3`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `deac92c731cf64c7e12af7eebc3746c63324c63ac649574791ad7aeb7c302141`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `8be428f88de0a13109d3c3c719fbf5c2451eed02ed662b5d9ec99ac2cb9394da`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | none / — / probable | 6908.53 | 0.009902 |
| 2 | none / — / probable | 5848.65 | 0.009252 |
| 3 | none / — / probable | 4038.96 | 0.008372 |
| Консенсус | none / — / probable | 16796.13 | 0.027526 |

Один запуск, мс: среднее 5598.709958, min–max 4038.955709–6908.525625, σ 1184.753096.

Один запуск, USD: среднее 0.009175, min–max 0.008372–0.009902, σ 0.000627.

[Журнал повторов](../../../predictions.jsonl)
