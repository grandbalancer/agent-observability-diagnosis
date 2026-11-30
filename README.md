# agent-observability-diagnosis

Диагностика сбоев LLM-агента по трейсу: по `trace_id` и комментарию инженера сервис находит первый неверный шаг агента, вид сбоя и подтверждает диагноз повторными запусками. Агент для MVP — поисковый агент [Junkie](https://github.com/qrvmil/junkie/tree/8f890da7a2e0f978eaf2ae74bf4b448334a420fb) соседней команды.

Авторы: Корниенко Н. Д., Коняшкин Т. С., Устименко Г. В.

## С чего начать

| Что нужно | Где |
|---|---|
| Весь проект: контракт, бюджеты, архитектура, eval-план, замер, риски | [design_doc.md](design_doc.md) |
| Главное архитектурное решение | [adr/0001-replay.md](adr/0001-replay.md) |
| КТ-2: eval-сеты, метрики, ground truth, разметка | [kt2/README.md](kt2/README.md) |
| КТ-3: харнесс, сценарии, прогоны, модель | [kt3/README.md](kt3/README.md) |
| Итоговые числа | [design doc §8.3](design_doc.md#83-замер-на-dev) |

## Структура

```
design_doc.md                  design doc (версия 0.7)
adr/                           архитектурные решения
kt2/                           методика оценивания (КТ-2)
├── agent_eval/                копия eval-сета Junkie на закреплённом коммите
└── service_eval/              наш eval-сет: dev.jsonl (54), holdout/manifest.json (26, сам набор вне git),
    ├── taxonomy.md            шаги агента и виды сбоев
    ├── evidence_checks.jsonl  условия на сохранённых значениях для проверки доказательств
    ├── annotation/            слепые карточки, офлайн-форма разметки form.html
    └── scripts/               validate.py, agreement.py, make_cards.py, make_annotation_form.py
kt3/                           харнесс и прототип (КТ-3)
├── *.py                       junkie-ref, диагност, B0, песочница, метрики, сценарии, адаптеры модели
├── prompts/                   промпты агента и модели диагноста
├── model_runs/claude/         записанные запросы и ответы модели (прогон без API и оплаты)
├── results/current/           прогон без модели: B0, правила, правила с повторами
├── results/model-claude/      прогон с моделью: правила + модель, с повторами и без
├── h0.md, h0-cards/           пилот замера времени инженера (H0)
└── m7-human.md                ручная проверка доказательств
```

## Запуск

Python 3.10+, `pip install -r kt3/requirements.txt` и [ZIP коммита Junkie](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip).

```sh
python kt2/service_eval/scripts/validate.py
python -m unittest kt3.test_kt3
python -m kt3.run --junkie /path/to/junkie.zip --mode ablation --out kt3/results/local-run
python -m kt3.run --junkie /path/to/junkie.zip --mode ablation --model-config kt3/model_runs/claude/config.json --out kt3/results/local-run-model
```

## Статус

| КТ | Состояние |
|---|---|
| КТ-1 | сдана, ветка `KT1` |
| КТ-2 | сдана; исправления по ревью — в ветке `KT3`, коммит «КТ-2: исправления по ревью». Двойная разметка: A зафиксирована, B в работе |
| КТ-3 | ветка `KT3`: харнесс, 7 многошаговых сценариев, B0, замер с моделью и без. Открыто: пилот H0, ручная проверка M7 |
