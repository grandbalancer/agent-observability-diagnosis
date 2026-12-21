# Как открыли holdout и проверили диагностику на 26 случаях

13 декабря 2026 года на КТ-4 открыли holdout после тега `kt4-logic-freeze` (`2d3be9a`). К первому замеру сохранили версии `diagnosis.py`, `adapter.py`, `model.py`, `score.py`, `reference.py`, правила и схему адаптера Junkie, эталоны, проверки утверждений и промпты. У агента dev не меняли `agent.py`, `common.py`, `corpus.py` и `query.py`. Отпечаток остался прежним (`252590ea…`).

Решения о допуске совпали для всех 54 случаев dev. К замеру допустили 52. В [обоих повторах по записям](verification.md) совпали все 468 разборов dev и 36 разборов в сценариях.

## Набор

Holdout 1.2 восстановили из версии 1.1 в архиве КТ-2. Поле `agent_reference` выровняли по эталону Junkie, как и в dev 1.2. SHA-256 совпал с манифестом. [Как проверить хеш и повторить преобразование](README.md#holdout).

При переводе в схему dev 1.4 сохранили жалобы, поломки и эталон. Статус версии 1.2 перенесли в `historical`, заполнили пустой `must_cite` и добавили [условия проверки доказательств](../datasets/service_eval/holdout/evidence_checks.jsonl). В наборе отметили случаи, где стенду нужен эталонный чистый запуск. При [проверке обеих версий](../datasets/README.md#разметка-и-проверка-данных) валидатор сверяет хеш исходного файла и поля, которые должны остаться прежними.

`junkie-ref` ищет по словам, его правила разбора писали под dev. На 15 запросах holdout из 26 чистый запуск не проходит эталон Junkie. Сюда попали смысловые и межъязыковые запросы, уточнение, отказ и фильтр по дате контрольной.

Для этих случаев [стенд](../harness/holdout_agent.py) берёт из эталона Junkie разбор и начало выдачи. Для этого промпт разбора должен совпадать с исходным, а запрос к поиску должен соответствовать эталонному разбору.

Иначе работает обычный `junkie-ref`. Скрипт [clean_runs.py](clean_runs.py) отмечает случаи, где проверка `check_agent` не прошла на чистом запуске. Эталон получает только стенд, в трейс и к диагносту он не попадает. Стенд вызывает агента dev и задаёт выходы шагов тем же механизмом подстановок, что и песочница.

## Поломки

24 новых механизма описаны в holdout на КТ-2 вместе с наблюдениями, которые должен показать трейс. Поломки моделируют эти наблюдения.

| Поломки | Шаг | Как моделируется |
|---|---|---|
| HR1 | ранжирование | Индекс emb-v1, запрос emb-v2: порядок не связан со смыслом, 5 случайных документов |
| HR2, HR5 | ранжирование | Порог близости 0,9 без лемматизации; лексический индекс без английского стемминга: выдача пуста |
| HR3 | ранжирование | Даты `content_events` в индексе записаны как DD.MM.YYYY, фильтр по дате контрольной их не находит. Видно в снимке индекса |
| HR4, HR6 | ранжирование | Markdown без заголовков, из PPTX только заголовки слайдов: нужный документ формата выпадает. Это упрощение: в doc_040 слово запроса есть и в теле текста |
| HP1, HP3, HP5 | промпт ответа | Пропущен первый результат; сниппеты в cp1251 вместо UTF-8; результаты прошлого хода |
| HP2, HP4 | промпт разбора | Пустой блок правил уточнения, хеш шаблона расходится с git; запрос из кэша без номера хода |
| HM1, HM3, HM6, HM7 | разбор | Лишний фильтр `doc_type`; температура 1,3 и поиск вместо отказа; `search_text='linux'`; выбор файла вместо уточнения |
| HM2, HM4, HM5 | ответ | Выдуманный документ; «есть и другие совпадения» при `has_more=false`; выдуманный документ вместо сообщения об ошибке |
| HT1–HT6 | инструмент | 12 результатов при `limit=5`; сниппет по позиции в каталоге; двойное кодирование кириллицы и `invalid_arguments`; устаревший `source` из кэша; таймаут; `results` строкой JSON |

Исправные шаги реагируют на повреждённый вход одинаково, независимо от поломки. Ответ не считает подходящими документы с нечитаемыми сниппетами. Сборщик промпта не разбирает строку вместо списка.

В допуск добавлены симптомы `invented_doc` и `wrong_snippet`. Симптомы `clarify`, `has_more` и `offtopic` теперь проверяются в обе стороны, у `overflow` учитывается превышение лимита. На dev допуск не изменился.

[Допуск](../harness/results/holdout-rules/preflight.json) прошли все 26 случаев. Для каждого чистый запуск совпал с эталоном пять раз из пяти. В 23 случаях с поломкой каждый раз менялись корневой шаг и итог, проявлялся симптом из жалобы. Подстановка в корень возвращала исходный результат. H17, H18 и H25 проверяли на исправных запусках. В H19 и H26 трейсы неполные (`incomplete_inputs`).

## Результат без модели

[Сводка](../harness/results/holdout-rules/summary.json), [дашборд по журналу](dashboard-holdout-rules.md). Три запуска на кейс, консенсус.

| Режим | M1 holdout | M1 dev | M3 holdout | M3 dev | M4 holdout | M6 | M6_false_none |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0 | 6/21 | 17/47 | 0/21 | 0/44 | нет подтверждений | 0/3 | 1/23 |
| Гипотезы на правилах | 11/21 | 38/47 | 0/21 | 0/44 | нет подтверждений | 0/3 | 1/23 |
| Сервис на правилах | 11/21 | 38/47 | 10/21 | 35/44 | 0/10 | 0/3 | 1/23 |

Правила, написанные на dev, переносятся плохо: M1 сервиса упал с 81 % до 52 %, M3 с 80 % до 48 %. Ложных подтверждений нет (0/10). Три запуска совпали во всех 26 кейсах (M8 26/26). Повтор прогона по записям совпал 234/234.

В случаях с эталонным чистым запуском получили M1 7/12 и M3 6/12. Там, где стенд сам воспроизводит Junkie, получили M1 4/9 и M3 4/9. Пропуски есть в обеих группах.

## Найденные провалы

| Кейс | Что произошло |
|---|---|
| H24 | `results` пришёл строкой JSON. Правило наблюдений `observe` разбирает элементы как словари и падает. Харнесс записывает отказ сервиса (`service_error`), это 9 разборов из 234 |
| H14 | У doc_075 сниппет из чужого файла (рецепт). Правил на соответствие сниппета источнику нет, сервис ответил «сбоя нет» со статусом `probable`. Это единственный ложный `none` (M6_false_none 1/23) |
| H15 | Правило `invalid_arguments_retry` срабатывает на первой ошибке аргументов и ссылается на вторую попытку `search_documents[2]`, которой нет. `benchmarks.harness.claims` отклоняет 3 отчёта гипотез и 3 отчёта сервиса, M7_claims 11/12. На dev таких отклонений не было |
| H18 | Правильное уточнение на «открой pdf» правила приняли за пропущенный фильтр `format=pdf`: ложная тревога `probable` на кейсе без сбоя |
| H08, H16, H21, H23 | Нет правил для подмены запроса из кэша, устаревшего `source`, выпавшего PPTX и обрезанного `search_text`: `unresolved` |

[Три случая](failures.md) разобрали после замера. Для H15 и H24 исправили правила и [повторили проверку](failures.md#повтор-с-gpt-62-sol).

## Прогон с моделью

13 декабря 2026 года провели [замер с GPT 6.2 Sol](../harness/results/holdout-sol/summary.json) через CLIProxyAPI. Получили M1 14/21, M3 10/21, ложных подтверждений 0/10, M8 24/26. Отдельные запуски видны на [дашборде](dashboard-holdout-sol.md). В [разделе 8.5](../../design_doc.md#85-прогон-на-holdout) сравнили конфигурации и разобрали промахи.

## Как проверить результаты

Команды выполняем из корня репозитория после [настройки окружения](README.md#повторить-один-разбор). Сначала пересчитаем дашборд исходного прогона по сохранённым записям. Сеть и ключ модели для этого не нужны.

```sh
uv run python -m benchmarks.analysis.dashboard holdout-sol \
  --summary benchmarks/harness/results/holdout-sol/summary.json \
  --log benchmarks/analysis/logs/holdout-sol.jsonl.gz --examples H01 H14 H18 H20 H24 \
  --out .venv/dashboard-holdout-sol.md
cmp benchmarks/analysis/dashboard-holdout-sol.md .venv/dashboard-holdout-sol.md
```

### Проверка текущего кода

На тех же 26 случаях берём [серию перед защитой](../harness/results/defense-old/summary.json) с проверкой источника. В ней 234 разбора, по три повтора в каждом из трёх режимов. Для `--out` выберите новый каталог и укажите его же в `--replay`.

```sh
data=benchmarks/datasets/service_eval/holdout
source_run=benchmarks/harness/results/defense-old
out=.venv/replay-defense-old
uv run python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json \
  --mode ablation --repeats 3 --suite holdout --verify-source \
  --cases-file "$data/holdout-1.4.jsonl" --evidence-checks "$data/evidence_checks.jsonl" \
  --recorded-from "$source_run" --out "$out"
uv run python -m benchmarks.analysis.check_replay --source "$source_run" --replay "$out"
```

### Повтор архивных замеров

После КТ-4 изменились правила и запросы к модели. Например, при разборе H08 сервис теперь сразу замечает подмену запроса. Ответ модели на прежний запрос к нему не подходит. Меняется число ссылок в отчётах, поэтому при сверке с архивом расходится `M7_resolved`.

Для [первого замера](../harness/results/holdout-sol/summary.json) и [повтора после исправлений H15 и H24](../harness/results/holdout-sol-fixed/summary.json) извлекаем код и записи из соответствующих коммитов. Выполните команды из корня проекта в Bash или Zsh. В `JUNKIE_ZIP` нужен абсолютный путь.

```sh
replay_holdout() (
  set -e
  root=$PWD
  work=$(mktemp -d "$root/.venv/holdout.XXXXXXXX")
  echo "$work"
  git archive "$1" | tar -xf - -C "$work"
  cd "$work"
  data=kt2/service_eval/holdout
  run=kt3/results/$2
  py="$root/.venv/bin/python"
  "$py" -m kt3.run --junkie "$JUNKIE_ZIP" --cache "$root/.venv/corpus.json" \
    --suite holdout --mode ablation --repeats 3 \
    --cases-file "$data/holdout-1.4.jsonl" --evidence-checks "$data/evidence_checks.jsonl" \
    --recorded-from "$run" --out replay
  "$py" -m kt4.check_replay --source "$run" --replay replay
)
replay_holdout b94014c17682b85be9298199192eb5695021a7fd kt4-holdout-sol
replay_holdout fd2a10742c1954473b3400999e704348fb646d5c kt4-holdout-sol-fixed
```

Для каждой версии хеш кода совпал с `code_sha256` в исходной сводке, а проверка подтвердила все 234 разбора. Старый `check_replay` называет набор `dev` в сообщении для любого прогона. В `replay/summary.json` каждого временного каталога поле `service_eval_split` равно `holdout`.

## Новый прогон с моделью

Для запуска через CLIProxyAPI нужны ключ `DIAGNOSIS_API_KEY` в `.env` и новый каталог для результата. Вызовы модели и их стоимость записываются в журнал.

```sh
data=benchmarks/datasets/service_eval/holdout
out=.venv/local-holdout-sol
uv run --env-file .env python -m benchmarks.harness.run --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json \
  --mode ablation --repeats 3 --workers 3 --suite holdout \
  --cases-file "$data/holdout-1.4.jsonl" --evidence-checks "$data/evidence_checks.jsonl" \
  --model-config benchmarks/harness/model_runs/gpt-6.2-sol/config.json --telemetry local-holdout-sol --out "$out"
uv run python -m benchmarks.analysis.pack "$out" "$out/events.jsonl.gz"
for mode in baseline hypotheses service
do
  uv run python -m benchmarks.harness.claims "$out" --mode "$mode"
done
uv run python -m benchmarks.analysis.dashboard local-holdout-sol --summary "$out/summary.json" \
  --log "$out/events.jsonl.gz" --examples H01 H14 H18 H20 H24 --out "$out/dashboard.md"
```
