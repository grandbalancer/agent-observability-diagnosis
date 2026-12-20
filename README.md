# Диагностика сбоев агента

Инженер передаёт трейс или его ID и при необходимости добавляет жалобу. В отчёте видно, на каком шаге разошлись данные, что получил агент и что он передал дальше. Если несколько проверок указывают на разные шаги, диагност показывает расхождения и оставляет причину открытой.

У каждого проекта свой [профиль](profiles/README.md). Команда задаёт поля трейса, виды сбоев и правила проверки. К проекту можно подключить модель, репозиторий и локальную программу повтора.

## Первый разбор

В [учебном примере доставки](examples/dispatch/) агент открыл два заказа и взял адрес второго для доставки первого. Поменяли адрес и проверили, куда попала посылка. Пункт выдачи изменился, ответ «Заказ доставлен» остался тем же.

```sh
uv run --frozen --no-dev diagnose --project examples/dispatch/project.json --out .venv/dispatch
```

В `.venv/dispatch` появятся `report.md`, `report.html` и `report.json`. Для этого примера хватает локальных данных. В [бронировании](examples/booking/) есть только трейс, поэтому расхождение в номере рейса остаётся гипотезой.

## Запуск сервиса

Для своего агента откройте [настройку проекта](http://127.0.0.1:8000/setup) после запуска. По примерам трейсов можно выбрать поля, задать виды сбоев и проверить правила. [Как подключить готовый профиль](profiles/README.md#свой-проект).

```sh
uv run --frozen --no-dev --extra api python -m diagnose.api \
  --project travel=examples/booking/project.json \
  --project courier=examples/dispatch/project.json --out .venv/reports
```

```sh
curl -s http://127.0.0.1:8000/analyses -H 'Content-Type: application/json' \
  -d '{"project":"courier","trace_id":"dispatch-01","complaint":"Посылка пришла в другой пункт"}'
```

Ответ содержит `analysis_id`. Статус и результат доступны по `GET /analyses/{analysis_id}`. Готовый отчёт можно открыть по тому же адресу с окончанием `/report.html` или `/report.md`.

## На чём проверяли

В [диалогах авиакомпании](measurements/transfer/README.md) диагност нашёл первый ошибочный шаг в 14 из 70 случаев. Когда разделили жалобу и провал независимой проверки, получили 34 из 70. В двух знакомых сервисах на 60 диалогах других моделей с новыми клиентами результат вырос с 34 до 39 попаданий. При смене типа задачи эффект слабее, с 62 до 65 на 213 запусках.

В [магазине курса](measurements/README.md) повторили все 90 запусков. С кодом и без него верно указали первый ошибочный шаг в 9 из 17 размеченных случаев. С кодом получили 32 сигнала на 73 успешных заказах. В 31 случае из 32 модель указала на текст ответа, например на обещанный срок выплаты.

В [E119](pilot/measurements/series/E119.md) поиск нашёл файл с опечаткой в названии, а агент ответил, что файла нет. В плане был включён лишний вызов проверки. [Правку](pilot/public/junkie.patch) проверили на коде Junkie по трём сериям из 140 вопросов. По действию и попаданию нужного документа в первую пятёрку прошли 398 запусков из 420. До правки проходили 389. [Данные и ограничения проверки](pilot/validation.md).

Авторы проекта Корниенко Н. Д., Коняшкин Т. С. и Устименко Г. В.

## Материалы проекта

| Что нужно | Где |
|---|---|
| Весь проект: контракт, бюджеты, архитектура, eval-план, замер, риски | [design_doc.md](design_doc.md) |
| Главное архитектурное решение | [adr/0001-replay.md](adr/0001-replay.md) |
| КТ-2: eval-сеты, метрики, ground truth, разметка | [kt2/README.md](kt2/README.md) |
| КТ-3: харнесс, сценарии, прогоны, модель | [kt3/README.md](kt3/README.md) |
| КТ-4, часть Глеба | [Сравнение с КТ-3](kt4/regression.md), [метрики одного запуска и консенсуса](kt3/results/current/dev-report.md) |
| Дашборды контрольных наборов | [Открытые запуски Junkie](dashboard/junkie.html), [дашборды по журналам](dashboard/) |
| КТ-4, разбор по ID | [Запуск и реплей](kt4/README.md), [сводка](kt4/dashboard.md), [пример S39](kt3/results/kt4-sol/reports/service/S39/report.md) |
| Проверка на запусках Junkie | [Что получилось на тех же десяти запросах и на новых вопросах](pilot/validation.md), [исходная проверка без кода](kt4/real-junkie.md) |
| Локальный повтор на коде Junkie | [Разбор жалобы](pilot/reproduce.md), [пример с PDF](pilot/measurements/review/full-02/E45.md), [повтор 420 запусков](pilot/public/README.md) |
| Подключение другого агента | [Настройки проекта](profiles/README.md), [проверка переноса](measurements/README.md) |
| КТ-4, holdout | [Открытие и прогон](kt4/holdout-run.md), [разборы провалов](kt4/failures.md), [дашборд](kt4/dashboard-holdout-sol.md) |
| Итоговые числа | [dev, §8.3](design_doc.md#83-замер-на-dev), [holdout, §8.5](design_doc.md#85-прогон-на-holdout) |

[Повтор с Sol после исправлений H15 и H24](kt4/failures.md#повтор-с-gpt-62-sol) и [решение об эскалации](kt4/escalation-fixed.md).

## Структура

```
design_doc.md                  design doc (версия 1.4)
adr/                           архитектурные решения
kt2/                           методика оценивания (КТ-2)
├── agent_eval/                копия eval-сета Junkie на закреплённом коммите
└── service_eval/              наш eval-сет: dev.jsonl (54), holdout/ (26, открыт на КТ-4),
    ├── dev15/                 22 дополнительных кейса для отладки
    ├── taxonomy.md            шаги агента и виды сбоев
    ├── evidence_checks.jsonl  условия на сохранённых значениях для проверки доказательств
    ├── annotation/            слепые карточки, форма разметки, две разметки, согласие и разбор расхождений
    └── scripts/               validate.py, agreement.py, make_cards.py, make_annotation_form.py
kt3/                           харнесс и прототип (КТ-3)
├── *.py                       junkie-ref, диагност, B0, песочница, метрики, сценарии, адаптеры модели
├── prompts/                   промпты агента и модели диагноста
├── model_runs/gpt-6.2-sol/    настройки GPT 6.2 Sol для живого прогона
├── results/current/           прогон без модели: B0, правила, правила с повторами
├── results/gpt-6.2-sol/       исторический прогон КТ-3 с Sol
├── results/kt4-freeze*/       замеры до подключения трейсинга
├── results/kt4-rules/         правила с трейсингом
├── results/kt4-sol/           GPT 6.2 Sol с трейсингом
├── results/kt4-holdout-*/     holdout: правила, Sol, правила после исправлений
├── h0.md, h0-cards/           пилот замера времени инженера (H0)
└── m7-human.md                ручная проверка доказательств
kt4/                           Langfuse, сводки и проверка переноса
dashboard/                     дашборды dev, dev 1.5 и holdout
pilot/                         локальный повтор поиска Junkie
diagnose/                      пакет Python, CLI, HTTP и отчёты
profiles/                      таксономии, правила и доступные участки кода
examples/                      примеры выгрузки и повтора
measurements/                  результаты проверки переноса
```

## Как повторить замеры курса

Python 3.12, `uv sync --frozen` и [ZIP коммита Junkie](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip).

```sh
uv run python kt2/service_eval/scripts/validate.py
uv run python -m unittest discover -s kt3 -t .
PYTHONHASHSEED=42 uv run python -m kt3.run --junkie /path/to/junkie.zip --mode ablation --out kt3/results/local-run
PYTHONHASHSEED=42 uv run python -m kt3.run --junkie /path/to/junkie.zip --mode ablation --model-config kt3/model_runs/gpt-6.2-sol/config.json --out kt3/results/local-run-model
```

Для прогона с моделью задайте клиентский ключ CLIProxyAPI в `DIAGNOSIS_API_KEY`.

## Статус

| КТ | Состояние |
|---|---|
| КТ-1 | сдана, ветка `KT1` |
| КТ-2 | Сдана. Исправления по замечаниям преподавателя вошли в ветку `KT3`. Двойная разметка 20 карточек: вид 18/20 (κ 0,87), шаг 18/20 (κ 0,87), расхождения разобраны в [adjudication.jsonl](kt2/service_eval/annotation/adjudication.jsonl) |
| КТ-3 | Сдана, ветка `KT3`: харнесс, 7 многошаговых сценариев, B0, замер с моделью и без, пробный замер H0 (авторы, только время) |
| КТ-4 | Ветка `KT4`: трейсинг в Langfuse, реплей без модели, дашборды, прогон holdout ([§8.5](design_doc.md#85-прогон-на-holdout)), [три разбора провалов](kt4/failures.md), исправления по ревью КТ-4 ([§8.6](design_doc.md#86-оценка-решения-об-эскалации), [§9](design_doc.md#9-наблюдаемость)). Замер north-star и разметку внешними участниками добавим позже |
