# КТ-4. От трейса к диагнозу

В [S39](../kt3/results/kt4-sol/reports/service/S39/report.md) сервис проверяет две подстановки. Если убрать исправление первого шага, ошибка возвращается. В [S30](../kt3/results/kt4-sol/reports/service/S30/report.md) поиск сообщает об успехе, хотя запрос к базе завершился таймаутом. Оба разбора можно открыть локально и повторить по ID.

[Как разобрать реальную жалобу на коде Junkie](../pilot/reproduce.md). [Что удалось проверить на исходных запусках и новых вопросах](../pilot/validation.md). Дальше описан стенд с известными поломками.

В [сравнении перед защитой](defense.md) собрали результаты восьми прогонов. Есть [запросы с новой формулировкой](overlap.md), [парные запуски](pairs-protocol.md) и [расчёт времени на проверку отчёта](simulation/README.md). Команды для повтора без вызова модели приведены [в конце сравнения](defense.md#повторить-без-вызова-модели).

## Повторить один разбор

Из корня проекта выполните команды с Python 3.12 и uv. Для построения индекса нужен [ZIP Junkie](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip). По умолчанию команда реплея ищет его в папке Downloads. Путь можно указать в `JUNKIE_ZIP`. При первом запуске устанавливаются зависимости и загружается словарь токенизатора.

```sh
uv sync --frozen
export PYTHONHASHSEED=42
export JUNKIE_ZIP="$HOME/Downloads/junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip"
uv run python -m kt3.replay 85e778395a7248d8b1cb4515793f4748 --cache .venv/corpus.json
uv run python -m kt4.restore_path 85e778395a7248d8b1cb4515793f4748
```

Реплей читает снимок и ответы модели с диска. Повторяет подстановки и сверяет результат с одной строкой `predictions.jsonl`. В Markdown по кейсу показан итог голосования трёх запусков. Для всех полей пути добавьте `--full`. Команда `restore_path` работает и без корпуса.

## Дашборд

[Интерактивный дашборд](../dashboard/) можно собрать по журналам без запуска Langfuse.

## Открыть трейсы

[ADR-0003](../adr/0003-local-langfuse.md) описывает установку и вариант для Podman. Параметры для входа в [Langfuse](http://127.0.0.1:3000) находятся в локальном `.env`, поля `LANGFUSE_LOGIN_EMAIL` и `LANGFUSE_LOGIN_PASSWORD`.

```sh
uv run python -m kt4.setup_langfuse
docker compose up -d --wait
uv run python -m kt4.setup_langfuse --check
uv run python -m kt4.prompts
uv run python -m kt4.prompts --check
uv run python -m kt4.upload kt4/logs/sol.jsonl.gz
uv run python -m kt4.upload kt4/logs/rules.jsonl.gz
uv run python -m kt4.upload kt4/logs/replay.jsonl.gz
uv run python -m kt4.upload kt4/logs/junkie.jsonl.gz
uv run python -m kt4.upload kt4/logs/h24-crash.jsonl.gz
uv run python -m kt4.upload kt4/logs/holdout-rules.jsonl.gz
uv run python -m kt4.upload kt4/logs/holdout-sol.jsonl.gz
uv run python -m kt4.upload kt4/logs/holdout-sol-fixed.jsonl.gz
uv run python -m kt4.upload kt4/logs/dev15-sol-before.jsonl.gz
uv run python -m kt4.upload kt4/logs/dev15-sol-after.jsonl.gz
uv run python -m kt4.dashboard sol --summary kt3/results/kt4-sol/summary.json
```

| Пример | Что смотреть |
|---|---|
| [S39, составной сбой](http://127.0.0.1:3000/project/kt4-diagnosis/traces/85e778395a7248d8b1cb4515793f4748) | В `replay` сравнить `substitutions`, `omitted` и `correct` |
| [S30, ошибка базы](http://127.0.0.1:3000/project/kt4-diagnosis/traces/539fa7b2b1664d419ca98f56e542115e) | Из `get_trace` перейти по `agent_url`. У `search_documents` сверить `metadata.db.status_message` с `output.status` |
| [S47, таймаут при выборе шага](http://127.0.0.1:3000/project/kt4-diagnosis/traces/6e71574974954502bf9744feb50d5e56) | В записи с тега первый вызов завершился таймаутом, следующая попытка прошла |
| [Junkie, E16](http://127.0.0.1:3000/project/kt4-diagnosis/traces/bf426c4d12e74d588be0bc8a701a9a58) | Почему ошибка фильтра остаётся гипотезой при неполном трейсе |

После загрузки доступны дашборды [с Sol](dashboard.md), [без модели](dashboard-rules.md) и [на записанных ответах](dashboard-replay.md). Для пересчёта последних двух укажите `rules --summary kt3/results/kt4-rules/summary.json` или `replay --summary kt4/replay-check/summary.json`. Каждому новому живому прогону задайте своё имя, чтобы в дашборд не попали запуски других экспериментов.

## Повторить полный замер

Команды используют переменные из первого блока. Для каждого запуска укажите новый каталог. Первые две команды используют записанные ответы и сверяют их с замером [перед заморозкой](freeze.md). Третья запускает правила без модели.

```sh
uv run python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --recorded-from kt3/results/kt4-freeze --telemetry local-replay --out kt3/results/local-run-replay
uv run python -m kt4.check_replay --replay kt3/results/local-run-replay
uv run python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --workers 3 --telemetry local-rules --out kt3/results/local-run-rules
```

Для проверки записей финального запуска в первой команде замените `kt3/results/kt4-freeze` на `kt3/results/kt4-sol` и выберите другую папку вывода. При сверке укажите `--source kt3/results/kt4-sol --replay <папка вывода>`. Для отдельного разбора используем сохранённый трейс. Индекс и источник восстанавливаем из закреплённого корпуса и условий кейса. При сравнении полного прогона сверяем их с исходными снимками.

Живой прогон требует локальный CLIProxyAPI с доступом к `gpt-6.2-sol`. Укажите клиентский ключ `DIAGNOSIS_API_KEY` в окружении или в `.env`. [Конфигурация](../kt3/model_runs/gpt-6.2-sol/config.json) задаёт адрес шлюза, версию модели, параметры запроса и расчётные ставки. Журнал ответов нового запуска лежит рядом со сводкой. У сохранённых замеров он вынесен в `kt3/model_runs/<имя прогона>/responses.jsonl`.

```sh
out=kt3/results/local-run-sol
uv run --env-file .env python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --workers 3 --model-config kt3/model_runs/gpt-6.2-sol/config.json --telemetry local-sol --out "$out"
uv run python -m kt4.pack "$out" "$out/events.jsonl.gz"
uv run python -m kt4.upload "$out/events.jsonl.gz"
uv run python -m kt4.dashboard local-sol --summary "$out/summary.json"
```

## Дополнительные кейсы dev 1.5

[На 22 кейсах](../kt2/service_eval/README.md#дополнительные-кейсы-dev-15) проверили четыре новых механизма и десять исправных запусков. Чтобы повторить замер после правок на записанных ответах Sol, из корня выполните

```sh
src=kt3/results/kt4-dev15-sol-after
out=.venv/replay-dev15
uv run python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --suite dev15 --mode ablation --repeats 3 --recorded-from "$src" --out "$out"
uv run python -m kt4.check_replay --source "$src" --replay "$out"
uv run python -m dashboard --from-logs --suite dev15
```

Замер до правок относится к `af77246`. Готовые отчёты и журнал есть в текущей ветке. На этапе dev 1.5 для подбора и оценки новых правил открытый holdout не использовали. Позже на нём перепроверили уже известные ошибки.

## Holdout

После открытия holdout исходный файл и версия 1.4 лежат в `kt2/service_eval/holdout/`. Хеш исходника записан в [манифесте](../kt2/service_eval/holdout/manifest.json).

**Откуда файл.** На КТ-4 нашёлся только архив КТ-2 от 28.10 с версией 1.1. Её хеш совпадает с манифестом 1.1 из того же архива. Версия 1.2 закоммичена в тот же вечер и отличается от 1.1 одним изменением: `agent_reference` выровнен по эталону Junkie, как в dev 1.2. Команда с `--from-1.1` повторяет это выравнивание и принимает результат, только если SHA-256 совпал с манифестом 1.2. Хеш совпал, изменился один кейс из 26.

**Что можно менять.** Вторая команда переводит схему 1.2 в схему dev 1.4: статус уходит в `historical`. Жалобы, поломки и эталон остаются замороженными. После открытия заполняются только `must_cite` (в 1.2 он пуст у всех кейсов) и `holdout/evidence_checks.jsonl`. `validate.py` с `--holdout-original` сверяет хеш по исходному файлу и отклоняет любые другие изменения. Механизмы поломок добавляются только в агент `junkie-ref`. Для исходного замера использовали версию с тегом `kt4-logic-freeze`. Команды ниже относятся к открытию holdout. В текущей ветке уже есть новые правила dev 1.5.

```sh
uv run python -m kt4.holdout kt2/service_eval/holdout/holdout.jsonl --from-1.1 /путь/к/kt2/service_eval/holdout/holdout.jsonl  # только если файла 1.2 нет
uv run python -m kt4.holdout kt2/service_eval/holdout/holdout.jsonl
uv run python -m kt4.clean_runs --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json
python3 kt2/service_eval/scripts/validate.py --holdout kt2/service_eval/holdout/holdout-1.4.jsonl --holdout-original kt2/service_eval/holdout/holdout.jsonl
git diff kt4-logic-freeze -- kt3/diagnosis.py kt3/adapter.py kt3/model.py kt3/score.py kt3/reference.py kt3/adapters kt3/prompts
holdout=(--suite holdout --cases-file kt2/service_eval/holdout/holdout-1.4.jsonl --evidence-checks kt2/service_eval/holdout/evidence_checks.jsonl)
uv run python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --repeats 3 --workers 3 "${holdout[@]}" --telemetry holdout-rules --out kt3/results/kt4-holdout-rules
uv run --env-file .env python -m kt3.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --repeats 3 --workers 3 "${holdout[@]}" --model-config kt3/model_runs/gpt-6.2-sol/config.json --telemetry holdout-sol --out kt3/results/kt4-holdout-sol
uv run python -m kt4.pack kt3/results/kt4-holdout-sol kt4/logs/holdout-sol.jsonl.gz
uv run python -m kt4.dashboard holdout-sol --summary kt3/results/kt4-holdout-sol/summary.json --log kt4/logs/holdout-sol.jsonl.gz --examples H01 H14 H18 H20 H24
```

`kt4.clean_runs` отмечает кейсы, где чистый `junkie-ref` не проходит эталон Junkie. Для них [стенд holdout](../kt3/holdout_agent.py) строит эталонный чистый запуск. Новые поломки живут в том же модуле, агент dev не меняется. Результаты, механизмы и найденные провалы — в [holdout-run.md](holdout-run.md). Набор кейсов и условия доказательств записываются в сводку прогона. Реплей, `kt3.claims`, `kt4.check_replay` и дашборд берут их оттуда. Путь проверен на семи dev-кейсах с новыми ID. Решения совпали с исходными кейсами, реплей и дашборд по журналу сработали. Отбор 20 кейсов и комплекты для замера времени описаны в [north-star.md](north-star.md), разметка P3 и P4 — в [annotation.md](annotation.md).

## Повтор с Sol после исправлений

[Сравнение H15 и H24](failures.md#повтор-с-gpt-62-sol) относится к версии `4f30742`. Прогон сохранён в `kt3/results/kt4-holdout-sol-fixed`. В [конфигурации замера](../kt3/model_runs/kt4-holdout-sol-fixed/config.json) указан временный порт локального прокси. Для нового запуска через CLIProxyAPI берите `kt3/model_runs/gpt-6.2-sol/config.json` и новую папку вывода. Для проверки готовых отчётов доступ к модели не нужен.

```sh
uv run python -m kt4.escalation --fixed
uv run python -m dashboard --from-logs --suite holdout
```

## Проверки

```sh
uv run python -m unittest discover -s kt3 -t .
uv run python -m unittest kt4.test_privacy kt4.test_real_junkie kt4.test_holdout
uv run python kt2/service_eval/scripts/validate.py
uv run python -m kt4.check_replay
uv run python -m kt4.real_junkie
uv run python -m kt4.escalation --out kt4/escalation.md --json kt4/escalation.json
uv run python -m kt4.huge_trace --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out kt4/huge-trace.json
uv run python -m kt4.crash_demo --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out .venv/h24-crash
uv run python -m kt4.pack .venv/h24-crash kt4/logs/h24-crash.jsonl.gz
for run in kt3/results/kt4-* kt4/replay-check
do
  for mode in baseline hypotheses service
  do
    uv run python -m kt3.claims "$run" --mode "$mode"
  done
done
```

Последний цикл проверяет и старые отчёты. В исходном прогоне H15 проверка отклоняет ссылку на несуществующую вторую попытку. В первых двух сериях на новых запросах она находит ошибку в ссылке на дату в V27. Эти отчёты оставили в исходном виде для сравнения. Чтобы проверить только текущие серии, укажите в цикле `kt3/results/kt4-defense-revision` и `kt3/results/kt4-defense-catalog`.

[Оценка эскалации](escalation.md), [огромный трейс](huge-trace.json), [результаты проверки](verification.md), [сравнение перед заморозкой](freeze.md) и [разбор публичных трейсов](real-junkie.md).
