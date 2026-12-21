# Как повторить разбор на стенде JunkieRef

Стенд воспроизводит 52 запуска из [серии sol](../../benchmarks/harness/results/sol/traces). Нужны Python 3.12, uv и [архив документов Junkie](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip). Команду запускаем из корня проекта.

```sh
export JUNKIE_ZIP="$HOME/Downloads/junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip"
uv run --frozen python -m diagnose --project examples/junkie_ref/project.json \
  --trace S39 --complaint 'Просила из найденных за 18 октября оставить только docx, а он показал всё подряд.' \
  --out .venv/S39
```

Вместо S39 можно указать ID `696c66a37f164f71bd809e302df79804`. В `.venv/S39/report.md` видно, почему одной подстановки мало. В промпте пропала история с датой, а инструмент проигнорировал формат файла. Когда мы заменили результаты обоих шагов, агент трижды ответил верно. С каждой подстановкой по отдельности он трижды ошибся.

Стенд берёт сохранённый трейс и восстанавливает состояние агента для повторов. Комментарий поступает из заявки. Для повтора исходного эксперимента возьмите текст из поля `request.complaint` в записи запуска. Диагност работает по правилам, без вызова модели. Эти результаты относятся к учебному стенду с внесёнными ошибками. Для записей самого Junkie есть [отдельные настройки](../junkie/project.json).

## Разбор по ID из Langfuse

Если серия `sol` уже загружена в [локальный Langfuse](../../benchmarks/analysis/README.md#открыть-трейсы), используем [langfuse.json](langfuse.json). В корневом `.env` нужны адрес `LANGFUSE_HOST`, ID проектов `LANGFUSE_PROJECT_ID` и `LANGFUSE_AGENT_PROJECT_ID`, ключи `LANGFUSE_AGENT_PUBLIC_KEY` и `LANGFUSE_AGENT_SECRET_KEY`. Путь к архиву берём из `JUNKIE_ZIP`.

```sh
uv run --frozen python -m diagnose --project examples/junkie_ref/langfuse.json \
  --trace f08c70fe7dc5f094ec77969aef8bd520 \
  --complaint 'Просила из найденных за 18 октября оставить только docx, а он показал всё подряд.' \
  --out .venv/S39-langfuse
```

ID в команде относится к проекту агента в Langfuse. Поле `metadata.trace_id` связывает эту запись со снимком на стенде. Сервис сверяет версии кода, настроек и индекса, имена шагов, хеши входов и выходов. Если записи совпали, сервис заново проверяет гипотезы на локальных данных. Результат сохраняется в `.venv/S39-langfuse/report.md`.

Для второго примера возьмите ID `945e449c4b170c0a6d336f7b319ad566` и жалобу «Ничего не нашёл, хотя инструкция по headscale у меня точно есть». В этом запуске инструмент вернул пустой результат после таймаута базы.
