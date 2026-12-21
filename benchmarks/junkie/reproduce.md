# Как повторить разбор Junkie

Команды выполняем из корня проекта. Понадобятся `uv`, Python 3.12, `gh` с доступом к GitHub и [архив документов](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip). Сначала скачиваем исходники и открытые запуски. Для повторов берём сохранённые ответы Sol и оценки BGE и Turion. Ключи модели не нужны.

```sh
uv sync --frozen --python 3.12
export PYTHONHASHSEED=42
export JUNKIE_ZIP="$HOME/Downloads/junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip"
src=.venv/junkie
out=$(mktemp -d)
uv run python -m benchmarks.junkie.prepare "$src" --archives
```

## Разбор с моделью

В [настройках Junkie](../../examples/junkie/project.json) по умолчанию выключены вызовы модели. Чтобы получить новый план и предложение для разработчика, укажите `true` в `options.live` и перед запуском сервиса задайте ключ в `DIAGNOSIS_API_KEY`. Для планировщика нужен локальный CLIProxyAPI с `gpt-6.2-sol` на порту 8317. В `options.domain` опишите, какие документы лежат в архиве.

Для оценки новых пар запроса и документа укажите в `options.bge` путь к локальному снимку `BAAI/bge-reranker-v2-m3` версии `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`. В `options.python` можно передать путь к интерпретатору с `torch` и `transformers`. Без снимка доступны сохранённые оценки.

В `handoff` задана модель для последнего шага. Она получает жалобу, запрос, таксономию, входы и выходы шагов, ответ агента, результаты повтора и фрагменты кода. В примере установлен лимит 48 000 токенов на вход и 4 096 на ответ. Если модель недоступна, локальные результаты остаются в отчёте.

Для открытого архива включён `options.include_excerpt`. Сервис ищет в найденном документе отрывок и добавляет его в отчёт с номером страницы или абзаца. Сам отрывок в запрос к модели не входит.

## Одна жалоба

```sh
uv run python -m benchmarks.junkie --archives "$src" --trace E116 --code "$src" --corpus "$JUNKIE_ZIP" --out "$out/report"
cat "$out/report/report.md"
```

В E116 после удаления слова, которое дублировало фильтр, в выдачу возвращается `doc_075`. Вместо номера запроса можно указать полный ID трейса. Для E118 добавьте `--version 01`. В этой версии сохранился только вызов поиска. Для собственного файла запустите `--input` вместо `--archives` и `--trace`. Пример формата есть в [TF40](data/transfer/traces/TF40.json). Укажите `--cache-dir benchmarks/junkie/data/transfer` для его сохранённых оценок.

В [TF26](measurements/filters/TF26.md) отдельно видна роль двух фильтров. Это повтор инструмента для одного обращения.

```sh
uv run python -m benchmarks.junkie --input benchmarks/junkie/data/transfer/traces/TF26.json --cache-dir benchmarks/junkie/data/transfer --code "$src" --corpus "$JUNKIE_ZIP" --out "$out/filters"
cmp "$out/filters/report.md" benchmarks/junkie/measurements/filters/TF26.md
```

Для нового вопроса сохранённый план может не подойти. Тогда в локальном окружении с CLIProxyAPI задайте `DIAGNOSIS_API_KEY` и используйте `--live`. Модели передаются вопрос, слова поиска и при наличии текст жалобы. Архив остаётся локально. Если нужны оценки для новых кандидатов, укажите пути к локальным моделям через `--bge` и `--turion`. Проверки с кодом рассчитаны на закреплённые версии Junkie.

## Контрольный опыт E20

После подготовки архивов можно [сравнить два текста запроса и два варианта фильтра](measurements/e20/README.md) без сети. Фильтр из разметки используем только для этой проверки.

```sh
uv run --offline --no-sync python -B -m benchmarks.junkie.compare_filter --archives "$src" --trace E20 --code "$src" --corpus "$JUNKIE_ZIP" > "$out/e20.json"
cmp "$out/e20.json" benchmarks/junkie/measurements/e20/results.json
```

## Те же десять жалоб

```sh
uv run python -m benchmarks.junkie.complaints --archives "$src" --code "$src" --corpus "$JUNKIE_ZIP" --year-policy current --review --out "$out/complaints"
uv run python -m benchmarks.junkie.evaluate --complaints --results "$out/complaints"
cmp "$out/complaints/cases.csv" benchmarks/junkie/measurements/review/complaints/cases.csv
```

В E114 у даты нет года. Флаг `--year-policy current` разрешает принять год обращения. По умолчанию он остаётся неизвестным.

## 44 новых запроса

```sh
batch=benchmarks/junkie/data/transfer
uv run python -m benchmarks.junkie.benchmark --batch "$batch" --code "$src" --corpus "$JUNKIE_ZIP" --review --out "$out"
uv run python -m benchmarks.junkie.evaluate --labels "$batch/labels.jsonl" --results "$out/transfer"
cmp "$out/transfer/predictions.jsonl" benchmarks/junkie/measurements/transfer/predictions.jsonl
cmp "$out/transfer/summary.json" benchmarks/junkie/measurements/transfer/summary.json
```

В первой команде диагност выбирает рекомендацию. Только оценщик читает ожидаемые ответы. Чтобы повторить предыдущую версию, замените `--review` на `--passages`, выберите новую папку вывода и сравните с `benchmarks/junkie/measurements/transfer-before`.

## Выбор файла в диалоге

```sh
mkdir "$out/history"
uv run python -m benchmarks.junkie.history --archives "$src" --code "$src" --corpus "$JUNKIE_ZIP" > "$out/history/predictions.jsonl"
uv run python -m benchmarks.junkie.evaluate --history --results "$out/history"
cmp "$out/history/cases.csv" benchmarks/junkie/measurements/history/cases.csv
```

Для каждого вызова сверяем хеш запроса с записью Sol. Подменяем только решение `choose`, после него ответ собирает Junkie. В таблице указано число правильных ответов из трёх.

## Известные вмешательства

```sh
gen=benchmarks/junkie/data/consistency
run="$out/consistency"
PYTHONHASHSEED=0 uv run python "$gen/make_bench.py" --code "$src" --corpus "$JUNKIE_ZIP" --inputs benchmarks/junkie/data/reserve/traces --out "$run" --seed c1b7b6416786f4c34da093538305fa47
cmp "$run/labels.jsonl" "$gen/reserve/labels.jsonl"
uv run python -m benchmarks.junkie.verify --traces "$run/traces" --code "$src" --corpus "$JUNKIE_ZIP" --out "$run/predictions.jsonl"
uv run python "$gen/score.py" "$run/predictions.jsonl" "$run/labels.jsonl" --traces "$run/traces" > "$run/summary.json"
cmp "$run/summary.json" benchmarks/junkie/measurements/consistency/reserve/summary.json
```

Ключ вмешательств нужен только при сверке. Для сравнения без хешей добавьте `--ignore-digests` к `benchmarks.junkie.verify` и сопоставьте итог с `without.json` в той же папке. У двух серий одинаковый seed. Сопоставлять записи между сериями можно только по паре из имени набора и `trace_id`.

[Проверка патча на 420 запусках и 28 новых вопросах](public/README.md) использует более позднюю версию Junkie и отдельное окружение.
