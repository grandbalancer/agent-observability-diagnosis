# Повтор разбора без запроса к модели

По умолчанию запись выключена. Чтобы сохранить ответ модели, добавляем `--save-response`. Для примера нужен локальный сервер из `examples/sol.json` и ключ в `DIAGNOSIS_API_KEY`.

```sh
d=$(mktemp -d)
uv run --frozen --extra tokens python -m diagnose --project examples/booking/project.json \
  --trace booking-01 --live --model-config examples/sol.json --save-response --out "$d/live"
uv run --frozen python -m diagnose --project examples/booking/project.json \
  --trace booking-01 --recorded "$d/live/responses.jsonl" --out "$d/replay"
cmp "$d/live/report.json" "$d/replay/report.json"
```

Для повтора нужны тот же трейс, профиль и версия кода. Если передавали жалобу или `--failed-check`, указываем их снова. По хешу в поле `key` ищем ответ на этот запрос. В запись попадают гипотеза модели, цитаты и расход токенов. Файл доступен только владельцу.

Для API флаг `--save-response` указываем при запуске `python -m diagnose.api`. Сервер сохраняет ответ в `<out>/<analysis_id>/responses.jsonl`. Скачать его по HTTP нельзя.

## Лимит на вызов

В настройках модели можно указать цену миллиона входных и выходных токенов в долларах (`input_usd_per_million` и `output_usd_per_million`). По счётчикам провайдера считаем `usage.cost_usd` в `report.json`.

Если задан `max_call_usd`, до отправки оцениваем стоимость запроса с учётом `encoding` и максимальной длины ответа `max_output_tokens`. При превышении лимита оставляем результат правил и пропускаем вызов. Если провайдер насчитал больше токенов и лимит всё же превышен, сохраняем ответ и пропускаем повтор агента. В обоих случаях статус не выше `probable`.
