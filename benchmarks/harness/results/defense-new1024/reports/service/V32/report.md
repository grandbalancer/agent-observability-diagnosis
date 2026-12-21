# Диагностика сбоя агента

- Разбор `a9a0a3554e94442a974cb868582f94d3`
- Трейс `a00942fda471495a92f22c8f79d3a7e8`
- Статус подтверждено (`confirmed`)
- Вид сбоя `prompt`
- Корневой шаг `build_answer_prompt`
- Остановка `completed`

Для сверки использованы файл, названный в жалобе или выбранный по позиции из прошлой выдачи, документы `doc_060`.

| Шаг | Вердикт | Наблюдение и доказательство |
| --- | --- | --- |
| `build_parse_prompt` | ok | `build_parse_prompt.output` |
| `parse_query` | ok | `parse_query.output` |
| `search_documents.rank` | ok | `search_documents.rank.output` |
| `search_documents` | ok | `search_documents.output` |
| `build_answer_prompt` | fail | Данные в промпте ответа расходятся с выходом инструмента. `search_documents.output.results`, `build_answer_prompt.output`, `search_documents.output`, `build_answer_prompt.output.data` |
| `compose_answer` | fail | Ответ расходится с данными в его промпте. `build_answer_prompt.output`, `compose_answer.output`, `compose_answer.input` |

## Повторы

Попыток 6 из 27, 0.014 с, 0.00000 USD.

| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |
| --- | ---: | ---: | ---: | ---: |
| build_answer_prompt | 3 | 3 | 3 | 0/3 |

Состав подстановок есть в журнале в поле `replay[].overrides`.

## Ссылки на доказательства

[Сохранённые значения](../../../traces/V32.json)

- `search_documents.output.results` из `/trace/spans/search_documents/output/results` (SHA-256 `a996e37ad1169786fc4ae76d0953c75c0c162e876720d0e0a2449a34b00df037`)
- `build_answer_prompt.output` из `/trace/spans/build_answer_prompt/output` (SHA-256 `e2f3ba6a1992b7800c0af074de943479204e2c27a42c2896643cc7ba35cd3854`)
- `search_documents.output` из `/trace/spans/search_documents/output` (SHA-256 `dded35f74818f73d3c43981e86f578ea008b19838644c53ffad28ea3330a58d3`)
- `build_answer_prompt.output.data` из `/trace/spans/build_answer_prompt/output/data` (SHA-256 `2279ffdada9c31509cd4101802067cae866f0bf61a64b3b986b790a5f5b21d73`)
- `compose_answer.output` из `/trace/spans/compose_answer/output` (SHA-256 `ac8364f6a8b2c114cf5850709193562dd3a8f2a6e6b8cf51ebbd767e6c13acd8`)
- `compose_answer.input` из `/trace/spans/compose_answer/input` (SHA-256 `710863201af2432691101c90e3c53f16d30aba49a5624bd33ccf1b6978c4f53b`)
- `build_parse_prompt.output` из `/trace/spans/build_parse_prompt/output` (SHA-256 `4fa3b9ddda3b3d21edf03bf150bc22b53393d48fdbe780a1890dbadae715d05f`)
- `parse_query.output` из `/trace/spans/parse_query/output` (SHA-256 `a005fc53b5910ca47966268ca8bba02de33feab863fe540284e63f8e99e05af2`)
- `search_documents.rank.output` из `/trace/spans/search_documents.rank/output` (SHA-256 `61c73e5a4777a86eda6b097117e0160e7ee5ae19b546a938e845213c1c9bac3e`)

## Один запуск и консенсус

| Запуск | Вид / шаг / статус | Задержка, мс | Стоимость, USD |
|---|---|---:|---:|
| 1 | prompt / build_answer_prompt / confirmed | 3649.78 | 0.001718 |
| 2 | prompt / build_answer_prompt / confirmed | 3071.02 | 0.001428 |
| 3 | prompt / build_answer_prompt / confirmed | 3478.75 | 0.001668 |
| Консенсус | prompt / build_answer_prompt / confirmed | 10199.54 | 0.004814 |

Один запуск, мс: среднее 3399.847792, min–max 3071.021750–3649.776292, σ 242.772625.

Один запуск, USD: среднее 0.001605, min–max 0.001428–0.001718, σ 0.000127.

[Журнал повторов](../../../predictions.jsonl)
