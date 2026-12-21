# Как повторить разбор и проверить диагноз

В [S39](../harness/results/sol/reports/service/S39/report.md) сервис проверяет две подстановки. Если убрать исправление первого шага, ошибка возвращается. В [S30](../harness/results/sol/reports/service/S30/report.md) поиск сообщает об успехе, хотя запрос к базе завершился таймаутом. Оба разбора можно открыть локально и повторить по ID.

[Как разобрать реальную жалобу на коде Junkie](../junkie/reproduce.md). [Что удалось проверить на исходных запусках и новых вопросах](../junkie/validation.md). Дальше описан стенд с известными поломками.

В [сравнении перед защитой](defense.md) собрали результаты восьми прогонов. Есть [запросы с новой формулировкой](overlap.md), [парные запуски](pairs-protocol.md) и [расчёт времени на проверку отчёта](simulation/README.md). Команды для повтора без вызова модели приведены [в конце сравнения](defense.md#повторить-без-вызова-модели).

## Повторить один разбор

Из корня проекта выполните команды с Python 3.12 и uv. Для построения индекса нужен [ZIP Junkie](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip). По умолчанию команда реплея ищет его в папке Downloads. Путь можно указать в `JUNKIE_ZIP`. При первом запуске устанавливаются зависимости и загружается словарь токенизатора.

```sh
uv sync --frozen
export PYTHONHASHSEED=42
export JUNKIE_ZIP="$HOME/Downloads/junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip"
uv run python -m benchmarks.harness.replay 85e778395a7248d8b1cb4515793f4748 --cache .venv/corpus.json
uv run python -m benchmarks.analysis.restore_path 85e778395a7248d8b1cb4515793f4748
```

Реплей читает снимок и ответы модели с диска. Повторяет подстановки и сверяет результат с одной строкой `predictions.jsonl`. В Markdown по кейсу показан итог голосования трёх запусков. Для всех полей пути добавьте `--full`. Команда `restore_path` работает и без корпуса.

## Дашборд

[Интерактивный дашборд](../../dashboard/) можно собрать по журналам без запуска Langfuse.

## Открыть трейсы

[ADR-0003](../../adr/0003-local-langfuse.md) описывает установку и вариант для Podman. Параметры для входа в [Langfuse](http://127.0.0.1:3000) находятся в локальном `.env`, поля `LANGFUSE_LOGIN_EMAIL` и `LANGFUSE_LOGIN_PASSWORD`.

```sh
uv run python -m benchmarks.analysis.setup_langfuse
docker compose up -d --wait
uv run python -m benchmarks.analysis.setup_langfuse --check
uv run python -m benchmarks.analysis.prompts
uv run python -m benchmarks.analysis.prompts --check
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/sol.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/rules.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/replay.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/junkie.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/h24-crash.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/holdout-rules.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/holdout-sol.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/holdout-sol-fixed.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/dev15-sol-before.jsonl.gz
uv run python -m benchmarks.analysis.upload benchmarks/analysis/logs/dev15-sol-after.jsonl.gz
uv run python -m benchmarks.analysis.dashboard sol --summary benchmarks/harness/results/sol/summary.json
```

| Пример | Что смотреть |
|---|---|
| [S39, составной сбой](http://127.0.0.1:3000/project/kt4-diagnosis/traces/85e778395a7248d8b1cb4515793f4748) | В `replay` сравнить `substitutions`, `omitted` и `correct` |
| [S30, ошибка базы](http://127.0.0.1:3000/project/kt4-diagnosis/traces/539fa7b2b1664d419ca98f56e542115e) | Из `get_trace` перейти по `agent_url`. У `search_documents` сверить `metadata.db.status_message` с `output.status` |
| [S47, таймаут при выборе шага](http://127.0.0.1:3000/project/kt4-diagnosis/traces/6e71574974954502bf9744feb50d5e56) | В записи с тега первый вызов завершился таймаутом, следующая попытка прошла |
| [Junkie, E16](http://127.0.0.1:3000/project/kt4-diagnosis/traces/bf426c4d12e74d588be0bc8a701a9a58) | Почему ошибка фильтра остаётся гипотезой при неполном трейсе |

После загрузки доступны дашборды [с Sol](dashboard.md), [без модели](dashboard-rules.md) и [на записанных ответах](dashboard-replay.md). Для пересчёта последних двух укажите `rules --summary benchmarks/harness/results/rules/summary.json` или `replay --summary benchmarks/analysis/replay-check/summary.json`. Каждому новому живому прогону задайте своё имя, чтобы в дашборд не попали запуски других экспериментов.

## Повторить полный замер

Команды используют переменные из первого блока. Для каждого запуска укажите новый каталог. Первые две команды используют записанные ответы и сверяют их с замером [перед заморозкой](freeze.md). Третья запускает правила без модели.

```sh
uv run python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --recorded-from benchmarks/harness/results/freeze --telemetry local-replay --out .venv/local-run-replay
uv run python -m benchmarks.analysis.check_replay --source benchmarks/harness/results/freeze --replay .venv/local-run-replay
uv run python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --workers 3 --telemetry local-rules --out .venv/local-run-rules
```

Для проверки записей финального запуска в первой команде замените `benchmarks/harness/results/freeze` на `benchmarks/harness/results/sol` и выберите другую папку вывода. При сверке укажите `--source benchmarks/harness/results/sol --replay <папка вывода>`. Для отдельного разбора используем сохранённый трейс. Индекс и источник восстанавливаем из закреплённого корпуса и условий кейса. При сравнении полного прогона сверяем их с исходными снимками.

Живой прогон требует локальный CLIProxyAPI с доступом к `gpt-6.2-sol`. Укажите клиентский ключ `DIAGNOSIS_API_KEY` в окружении или в `.env`. [Конфигурация](../harness/model_runs/gpt-6.2-sol/config.json) задаёт адрес шлюза, версию модели, параметры запроса и расчётные ставки. Журнал ответов нового запуска лежит рядом со сводкой. У сохранённых замеров он вынесен в `benchmarks/harness/model_runs/<имя прогона>/responses.jsonl`.

```sh
out=.venv/local-run-sol
uv run --env-file .env python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --mode ablation --suite all --repeats 3 --workers 3 --model-config benchmarks/harness/model_runs/gpt-6.2-sol/config.json --telemetry local-sol --out "$out"
uv run python -m benchmarks.analysis.pack "$out" "$out/events.jsonl.gz"
uv run python -m benchmarks.analysis.upload "$out/events.jsonl.gz"
uv run python -m benchmarks.analysis.dashboard local-sol --summary "$out/summary.json"
```

## Дополнительные кейсы dev 1.5

[На 22 кейсах](../datasets/service_eval/README.md#дополнительные-кейсы-dev-15) проверили четыре новых механизма и десять исправных запусков. Чтобы повторить замер после правок на записанных ответах Sol, из корня выполните

```sh
src=benchmarks/harness/results/dev15-sol-after
out=.venv/replay-dev15
uv run python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --suite dev15 --mode ablation --repeats 3 --recorded-from "$src" --out "$out"
uv run python -m benchmarks.analysis.check_replay --source "$src" --replay "$out"
uv run python -m dashboard --from-logs --suite dev15
```

Замер до правок относится к `af77246`. Готовые отчёты и журнал есть в текущей ветке. На этапе dev 1.5 для подбора и оценки новых правил открытый holdout не использовали. Позже на нём перепроверили уже известные ошибки.

## Holdout

После открытия holdout исходный файл и версия 1.4 лежат в `benchmarks/datasets/service_eval/holdout/`. Хеш исходника записан в [манифесте](../datasets/service_eval/holdout/manifest.json).

**Откуда файл.** На КТ-4 нашёлся только архив КТ-2 от 28.10 с версией 1.1. Её хеш совпадает с манифестом 1.1 из того же архива. Версия 1.2 закоммичена в тот же вечер и отличается от 1.1 одним изменением: `agent_reference` выровнен по эталону Junkie, как в dev 1.2. Команда с `--from-1.1` повторяет это выравнивание и принимает результат, только если SHA-256 совпал с манифестом 1.2. Хеш совпал, изменился один кейс из 26.

**Проверка данных.** При переходе со схемы 1.2 на 1.4 статус перенесли в `historical`. Жалобы, поломки и эталон остались замороженными. После открытия набора заполнили `must_cite` и `holdout/evidence_checks.jsonl`. Для исходного замера использовали версию с тегом `kt4-logic-freeze`. В текущей ветке уже есть новые правила dev 1.5.

Оба файла есть в репозитории. Проверяем хеш исходника и допустимые изменения в готовом наборе. Последняя команда сравнивает файлы стенда на теге и в последнем коммите с учётом переноса каталога.

```sh
data=benchmarks/datasets/service_eval/holdout
uv run python benchmarks/datasets/service_eval/scripts/validate.py \
  --holdout "$data/holdout-1.4.jsonl" --holdout-original "$data/holdout.jsonl"
git diff kt4-logic-freeze:kt3 HEAD:benchmarks/harness -- diagnosis.py adapter.py model.py score.py reference.py adapters prompts
```

Чтобы отдельно повторить преобразование схемы, используйте новый файл в `.venv`. Команда `holdout` создаёт заготовку без добавленных вручную ссылок на доказательства. Для прогона ниже берём уже размеченную версию из репозитория.

```sh
uv run python -m benchmarks.analysis.holdout "$data/holdout.jsonl" --out .venv/holdout-draft.jsonl
uv run python -m benchmarks.analysis.clean_runs --cases .venv/holdout-draft.jsonl \
  --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json
```

Если в старом архиве есть только версия 1.1, вместо первой команды используйте `uv run python -m benchmarks.analysis.holdout .venv/holdout-1.2.jsonl --from-1.1 /путь/к/kt2/service_eval/holdout/holdout.jsonl --out .venv/holdout-draft.jsonl`.

Для нового прогона правил модель не нужна. На записанных ответах Sol можно [проверить текущий код](holdout-run.md#проверка-текущего-кода) или [повторить два замера КТ-4 на исходных версиях](holdout-run.md#повтор-архивных-замеров).

```sh
uv run python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json \
  --mode ablation --repeats 3 --workers 3 --suite holdout \
  --cases-file "$data/holdout-1.4.jsonl" --evidence-checks "$data/evidence_checks.jsonl" \
  --telemetry local-holdout-rules --out .venv/local-holdout-rules
```

`benchmarks.analysis.clean_runs` отмечает случаи, где чистый `junkie-ref` не проходит эталон Junkie. Для них [стенд holdout](../harness/holdout_agent.py) строит эталонный чистый запуск. В том же модуле заданы [новые поломки](holdout-run.md#поломки). Код агента dev не меняется.

Пути к набору и условиям проверки доказательств сохраняются в сводке прогона. Повтор, `benchmarks.harness.claims`, `benchmarks.analysis.check_replay` и дашборд читают их оттуда. На семи случаях dev с новыми ID проверили, что решения совпали с исходными и дашборд собрался по журналу. Для проверки с участниками подготовили [20 случаев для замера времени](north-star.md) и [задания для разметчиков P3 и P4](annotation.md).

## Повтор с Sol после исправлений

[Сравнение H15 и H24](failures.md#повтор-с-gpt-62-sol) относится к версии `4f30742`. Прогон сохранён в `benchmarks/harness/results/holdout-sol-fixed`. В [конфигурации замера](../harness/model_runs/holdout-sol-fixed/config.json) указан временный порт локального прокси. Для нового запуска через CLIProxyAPI берите `benchmarks/harness/model_runs/gpt-6.2-sol/config.json` и новую папку вывода. Для проверки готовых отчётов доступ к модели не нужен.

```sh
uv run python -m benchmarks.analysis.escalation --fixed
uv run python -m dashboard --from-logs --suite holdout
```

## Проверки

Для `check_replay` сначала выполните [полный повтор по записи](#повторить-полный-замер). Обязательный параметр `--replay` указывает на каталог этого повтора. В [архивной сводке](replay-check/summary.json) остался хеш кода прежнего замера.

```sh
uv run python -m unittest discover -s benchmarks/harness -t .
uv run python -m unittest benchmarks.analysis.test_privacy benchmarks.analysis.test_real_junkie benchmarks.analysis.test_holdout
uv run python benchmarks/datasets/service_eval/scripts/validate.py
uv run python -m benchmarks.analysis.check_replay --source benchmarks/harness/results/freeze --replay .venv/local-run-replay
uv run python -m benchmarks.analysis.real_junkie
uv run python -m benchmarks.analysis.escalation --out .venv/escalation.md --json .venv/escalation.json
uv run python -m benchmarks.analysis.huge_trace --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out .venv/huge-trace.json
uv run python -m benchmarks.analysis.crash_demo --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out .venv/h24-crash
uv run python -m benchmarks.analysis.pack .venv/h24-crash .venv/h24-crash.jsonl.gz
results=benchmarks/harness/results
for run in "$results"/defense-* "$results"/dev15-* "$results"/freeze* "$results"/holdout-* \
           "$results"/rules "$results"/sol benchmarks/analysis/replay-check
do
  for mode in baseline hypotheses service
  do
    uv run python -m benchmarks.harness.claims "$run" --mode "$mode"
  done
done
```

Последний цикл проверяет и старые отчёты. В исходном прогоне H15 проверка отклоняет ссылку на несуществующую вторую попытку. В первых двух сериях на новых запросах она находит ошибку в ссылке на дату в V27. Эти отчёты оставили в исходном виде для сравнения. Чтобы проверить только текущие серии, укажите в цикле `benchmarks/harness/results/defense-revision` и `benchmarks/harness/results/defense-catalog`.

[Оценка эскалации](escalation.md), [огромный трейс](huge-trace.json), [результаты проверки](verification.md), [сравнение перед заморозкой](freeze.md) и [разбор публичных трейсов](real-junkie.md).
