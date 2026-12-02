# Ручная проверка доказательств M7

Каждый из двух проверяющих получает собственную копию формы. Для каждого случая откройте отчёт и сохранённые входы. Найдите по ссылке конкретное значение в трейсе, индексе или источнике и проверьте, следует ли из него вывод о причине. Для вывода об отсутствии сбоя или нехватке данных проверьте, обосновано ли такое ограничение. Если заявлено подтверждение, сверьте счётчики до и после подстановки с событиями повторов в соответствующей записи [predictions.jsonl](results/gpt-6.2-sol/predictions.jsonl) по `analysis_id` отчёта.

Поставьте «да» или «нет» и укажите поле и значение, которые определили ваш ответ. После независимой оценки сохраните обе формы, разберите расхождения с привязкой к данным и посчитайте число обоснованных выводов из десяти. Цель в §3.1 дизайн-дока составляет минимум 9 из 10.

Выборка из 52 допущенных кейсов dev 1.4. Идентификаторы каталогов в `results/gpt-6.2-sol/reports/service` отсортированы по возрастанию, затем выбраны вызовом `random.Random(42).sample(ids, 10)` и отсортированы для выдачи. Для каждого случая используется опубликованный `report.md`.

| Кейс | Материалы | Вывод обоснован? | Поле, значение и пояснение |
|---|---|---|---|
| S02 | [Отчёт](results/gpt-6.2-sol/reports/service/S02/report.md) · [Данные](results/gpt-6.2-sol/traces/S02.json) | | |
| S07 | [Отчёт](results/gpt-6.2-sol/reports/service/S07/report.md) · [Данные](results/gpt-6.2-sol/traces/S07.json) | | |
| S08 | [Отчёт](results/gpt-6.2-sol/reports/service/S08/report.md) · [Данные](results/gpt-6.2-sol/traces/S08.json) | | |
| S09 | [Отчёт](results/gpt-6.2-sol/reports/service/S09/report.md) · [Данные](results/gpt-6.2-sol/traces/S09.json) | | |
| S15 | [Отчёт](results/gpt-6.2-sol/reports/service/S15/report.md) · [Данные](results/gpt-6.2-sol/traces/S15.json) | | |
| S16 | [Отчёт](results/gpt-6.2-sol/reports/service/S16/report.md) · [Данные](results/gpt-6.2-sol/traces/S16.json) | | |
| S18 | [Отчёт](results/gpt-6.2-sol/reports/service/S18/report.md) · [Данные](results/gpt-6.2-sol/traces/S18.json) | | |
| S36 | [Отчёт](results/gpt-6.2-sol/reports/service/S36/report.md) · [Данные](results/gpt-6.2-sol/traces/S36.json) | | |
| S43 | [Отчёт](results/gpt-6.2-sol/reports/service/S43/report.md) · [Данные](results/gpt-6.2-sol/traces/S43.json) | | |
| S50 | [Отчёт](results/gpt-6.2-sol/reports/service/S50/report.md) · [Данные](results/gpt-6.2-sol/traces/S50.json) | | |
