# Как повторить замер

Команды запускаем из корня репозитория. Для пересчёта по сохранённым прогнозам нужны исходные данные из GitHub и открытых выгрузок Sierra. Модель вызываем только в разделе «Новый запрос к модели».

```sh
uv sync --frozen
src=.venv/audit
uv run --frozen python -m examples.retail.dataset export "$src/airline" --airline
uv run --frozen python -m examples.retail.dataset export "$src/retail"
uv run --frozen python -m examples.transfer.export "$src"
uv run --frozen python -m examples.transfer.export "$src" --teams
uv run --frozen python -m examples.transfer.export "$src" --customers
```

В каждом каталоге есть исходники с разметкой в `source`. Для модели сформированы только сообщения и поля запроса. Прогнозы и журнал решений зафиксировали перед сверкой в коммитах `0ab47cb`, `9c0e5dd` и `e69b9a8`. В [таблице запусков](runs.csv) указаны числа токенов от провайдера. Последние две колонки содержат SHA256 списков хешей запросов и гипотез, упорядоченных по `trace_id`. Для сериализации использовали `json_bytes` из [common.py](../../../src/diagnose/common.py).

```sh
for name in retail alfworld webshop algorithm_generated handcrafted airline_new retail_new
do
  dir=benchmarks/experiments/transfer/$name
  uv run --frozen python -m examples.transfer.score "$src" "$name" \
    "$dir/before/predictions.jsonl" "$dir/after/predictions.jsonl" > "$src/$name/summary.json"
  cmp "$src/$name/summary.json" "$dir/summary.json"
done

dir=benchmarks/experiments/transfer/airline
uv run --frozen python -m examples.transfer.score "$src" airline \
  "$dir/before/predictions.jsonl" "$dir/after/predictions.jsonl" \
  --repeats "$dir/run2/predictions.jsonl" "$dir/run3/predictions.jsonl" > "$src/airline/summary.json"
cmp "$src/airline/summary.json" "$dir/summary.json"
```

В `summary.json` поле `accuracy` учитывает отказы, `precision` считается только по выданным шагам. В `early` и `late` попадают промахи до и после размеченного шага. Для `expected_random` складываем вероятности попадания при равномерном выборе действия ассистента в каждом запуске. В `majority` нужны два одинаковых шага из трёх, в `unanimous` все три.

## Новый запрос к модели

Следующие команды отправляют данные на сервер из [настроек](../../../examples/sol.json). Задайте ключ в переменной `DIAGNOSIS_API_KEY`. Пример для авиакомпании с известным провалом.

```sh
uv run --frozen python -m diagnose.record --project profiles/incident.json \
  --input "$src/airline/traces.jsonl" --out "$src/answers.jsonl" \
  --model-config examples/sol.json --live --failed-check

uv run --frozen diagnose --project profiles/incident.json \
  --input "$src/airline/traces.jsonl" --recorded "$src/answers.jsonl" \
  --batch --failed-check --out "$src/result"
```

Для исходного режима уберите `--failed-check` из обеих команд. Для каждого нового прогона укажите новый файл ответов и каталог результата. Повтор с тем же файлом дополняет пропущенные запросы.

| Наборы | Вход | Профиль в profiles | Настройки в examples |
| --- | --- | --- | --- |
| airline, retail | traces.jsonl | incident.json | sol.json |
| airline_new, retail_new | selected.jsonl | incident.json | sol.json |
| alfworld, webshop | selected.jsonl | interaction.json | transfer/sol.json |
| algorithm_generated, handcrafted | selected.jsonl | team.json | transfer/sol.json |

## Проверки в магазине курса

Нужна копия [репозитория курса](https://github.com/xufana/llm-system-engineering) с коммитом `b3448fee`. В первом запуске используем сохранённые гипотезы, во втором только правило повтора.

```sh
export COURSE_REPO="$(cd ../llm-system-engineering && pwd)"
export SHOP_TRACES="$PWD/.venv/shop-traces.jsonl"
uv run --frozen python examples/shop/export.py --repo "$COURSE_REPO" --out "$SHOP_TRACES"
uv run --frozen diagnose --project examples/shop/checked.json --batch --out .venv/checked
uv run --frozen python -m examples.transfer.effects .venv/checked/predictions.jsonl > .venv/checked/summary.json
cmp .venv/checked/summary.json benchmarks/experiments/transfer/shop/summary.json

uv run --frozen diagnose --project examples/shop/retries.json --input "$SHOP_TRACES" --batch --out .venv/retry
uv run --frozen python examples/shop/score.py --repo "$COURSE_REPO" \
  --predictions .venv/retry/predictions.jsonl --out .venv/retry
cmp .venv/retry/summary.json benchmarks/experiments/transfer/shop/retries/summary.json
```

## Обращения к оператору связи

Прогнозы для GPT-5.2 сохранили в `27544d7` и `fe54ed5`, для GLM-5 в `02fbf94`, для Sonnet 4.5 в `4de69d0`. Для [сверки пополнений](operator_sonnet/prices.csv) используем номера шагов из `6f82367`. В каждом каталоге файл `runs.csv` содержит число ответов, токены и хеши по трём профилям. При обрыве ответа повторяли запрос с теми же параметрами.

В выгрузках [GPT-5.2](https://raw.githubusercontent.com/sierra-research/tau2-bench/main/web/leaderboard/public/submissions/gpt-5-2-none_sierra_2026-02-26/submission.json), [GLM-5](https://raw.githubusercontent.com/sierra-research/tau2-bench/main/web/leaderboard/public/submissions/glm-5-think_sierra_2026-03-02/submission.json) и [Sonnet 4.5](https://raw.githubusercontent.com/sierra-research/tau2-bench/main/web/leaderboard/public/submissions/claude-sonnet-4-5_sierra_2026-02-26/submission.json) четыре запуска на задачу. Взяли первые. Команда экспорта проверяет хеш файла и оставляет `id` и `messages`. Шаги читаем из исходного массива сообщений.

Чтобы собрать полный профиль в форме, откройте [профиль оператора](../../../profiles/telecom.json), вставьте [условия успеха](../../../examples/transfer/criteria.txt) и загрузите текст регламента из `policy` первого запуска. Команда ниже собирает тот же файл. Во всех запусках сверяем хеш регламента с заранее сохранённым.

```sh
url=https://sierra-tau-bench-public.s3.us-west-2.amazonaws.com/submissions
mkdir -p .venv/operator .venv/operator_glm .venv/operator_sonnet
curl -fLsS --retry 2 "$url/gpt-5-2-none_sierra_2026-02-26/trajectories/gpt-5.2_none_telecom_gpt-5.2_4trials.json" \
  -o .venv/operator/results.json
curl -fLsS --retry 2 "$url/glm-5-think_sierra_2026-03-02/trajectories/glm-5_enabled_telecom_gpt-5.2_4trials.json" \
  -o .venv/operator_glm/results.json
curl -fLsS --retry 2 "$url/claude-sonnet-4-5_sierra_2026-02-26/trajectories/claude-sonnet-4-5_enabled_telecom_gpt-5.2_4trials.json" \
  -o .venv/operator_sonnet/results.json
for name in operator operator_glm operator_sonnet
do
  phone=.venv/$name
  uv run --frozen python -m examples.transfer.telecom "$phone/results.json" \
    --export "$phone/traces.jsonl" --full "$phone/full.json"
  uv run --frozen python -m diagnose.check --project "$phone/full.json" --input "$phone/traces.jsonl"
  uv run --frozen python -m examples.transfer.telecom "$phone/results.json" \
    --score "benchmarks/experiments/transfer/$name" --full "$phone/full.json" > "$phone/summary.json"
  cmp "$phone/summary.json" "benchmarks/experiments/transfer/$name/summary.json"
done
cmp .venv/operator/full.json .venv/operator_glm/full.json
cmp .venv/operator/full.json .venv/operator_sonnet/full.json
```

Для нового прогона с моделью задайте каталог с данными, например `phone=.venv/operator`. Используйте команды из раздела «Новый запрос к модели» с профилями `profiles/support.json`, `profiles/telecom.json` и `"$phone/full.json"`. Входом служит `"$phone/traces.jsonl"`. Во всех командах пропустите флаг `--failed-check`. Для сверки положите прогнозы и журнал решений в подкаталоги `support`, `telecom` и `full` одного каталога. Укажите его в `--score` и передайте `--full "$phone/full.json"`.
