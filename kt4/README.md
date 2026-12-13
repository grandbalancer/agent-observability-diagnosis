# КТ-4. От трейса к диагнозу

В [S39](../kt3/results/kt4-sol/reports/service/S39/report.md) сервис проверяет две подстановки. Если убрать исправление первого шага, ошибка возвращается. В [S30](../kt3/results/kt4-sol/reports/service/S30/report.md) поиск сообщает об успехе, хотя запрос к базе завершился таймаутом. Оба разбора можно открыть локально и повторить по ID.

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

## Проверки

```sh
uv run python -m unittest discover -s kt3 -t .
uv run python -m unittest kt4.test_privacy kt4.test_real_junkie
uv run python kt2/service_eval/scripts/validate.py
uv run python -m kt4.check_replay
uv run python -m kt4.real_junkie
for run in kt3/results/kt4-* kt4/replay-check
do
  for mode in baseline hypotheses service
  do
    uv run python -m kt3.claims "$run" --mode "$mode"
  done
done
```

[Результаты проверки](verification.md), [сравнение перед заморозкой](freeze.md) и [разбор публичных трейсов](real-junkie.md).
