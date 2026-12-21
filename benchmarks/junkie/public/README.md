# Проверка изменения в коде Junkie

В [E119](../measurements/series/E119.md) агент ответил, что нет файла `SimpleVLA-R.pdf`. После опечатки поиск уже вернул `doc_005`. Файл потерялся при дополнительном выборе. В плане модель поставила `verify_item=true`, хотя [инструкция](https://github.com/qrvmil/junkie/blob/305d6b4ce4db8e1573b943389190fd4444387b24/junkie/prompts/query.txt) исключает поиск по имени и запросы на бланки из такой проверки.

Сначала поменяли одно поле в плане и повторили оставшиеся шаги. Потом внесли [правку](junkie.patch) в копию Junkie и заново выполнили все запросы. Проверку владельца и прав доступа не меняли. Для [запросов без года](../measurements/series/E114.md) взяли правило [парсера](https://github.com/qrvmil/junkie/blob/305d6b4ce4db8e1573b943389190fd4444387b24/junkie/rules.py). Оно относится к одному дню загрузки без истории диалога. Год обращения применяем, только если распознаны те же день и месяц для обеих границ интервала.

## Три открытые серии

[Код агента](https://github.com/qrvmil/junkie/tree/305d6b4ce4db8e1573b943389190fd4444387b24), [записи модели и трейсы](https://github.com/qrvmil/junkie/tree/3657688fde433bf2b78ba9c309d6b0428670ab80/kt4/results). Проверили все 140 вопросов по три раза. Восстановили выдачу по коду, корпусу и решениям модели. Для всех 420 запусков сверили поля спанов с исходным журналом, порядок шагов и связи между ними. Время и расход токенов при повторе отличаются. Если вход следующего вызова или промпт изменился, его прежний ответ использовать нельзя.

Проверили, помогает ли выбирать результат, который совпал в двух других сериях. На 26 вопросах два ответа совпали и третий отличался. В 21 случае хватило замены одного поля, ещё раз потребовалась замена всего решения. Ни одна из 22 проверенных замен не изменила зачёт. В остальных четырёх случаях не хватило ответа модели с новым входом. [Сравнение по трейсам](../measurements/series/cases.csv).

Дальше проверили две конкретные гипотезы на тех же запусках. Успехом считаем верное действие и хотя бы один подходящий документ в первой пятёрке, когда нужен поиск.

| Условие | Проб | Стало лучше | Стало хуже |
| --- | ---: | ---: | ---: |
| Год загрузки по парсеру | 3 | 3 | 0 |
| Убрали `verify_item` при поиске по имени | 26 | 3 | 0 |
| Убрали `verify_item` при поиске бланка | 5 | 3 | 0 |
| Контроль, убрали `verify_item` в остальных случаях | 21 | 0 | 18 |

Контроль в правку не входит. В [E79](../measurements/series/E79.md) без проверки агент показывает найденные по словам файлы, хотя договора аренды среди них нет.

[После правки](../measurements/series/patch.json) зачёт получили 398 запусков из 420 вместо 389. Изменились ответы на четыре вопроса, E20, E114, E119 и E122. В трёх исправленных ответах про бланки из трёх документов подходит только один. Ещё в двух запусках E20 изменился фрагмент текста, а ID остался прежним. Вызовов модели стало 452 вместо 483, обращений к инструментам 689 вместо 695. Это число шагов по записям. Изменения цены и задержки по нему не измеряли.

## Проверка на новых вопросах

[28 вопросов](../data/patch/protocol.md) составили для этих же четырёх групп. Запустили исходный код с GPT 6.2 Sol. Для шага `choose` оставили только ID и имя файла. Новые ответы модели записали один раз. [Оба повтора](../measurements/patch/summary.json) дали 25 верных ответов и 35 вызовов. Модель сама оставила проверку только для личных документов. В PB03, PB07 и PB12 агент вернул бланки другого назначения. Общий выигрыш на новых вопросах не подтвердился.

## Как повторить

Понадобятся Python 3.12, `uv`, `git`, `gh` и [архив документов](https://github.com/qrvmil/junkie/archive/8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip). Команды запускаем из корня проекта. Для первой команды и установки зависимостей нужен доступ к GitHub и реестру пакетов. Дальше используем локальные записи. Нужна новая папка вывода.

```sh
export JUNKIE_ZIP="$HOME/Downloads/junkie-8f890da7a2e0f978eaf2ae74bf4b448334a420fb.zip"
base=$(mktemp -d)
src="$base/junkie"
out="$base/replay"
python3 benchmarks/junkie/public/public_source.py "$src" --corpus "$JUNKIE_ZIP"
uv sync --project "$src" --frozen --python 3.12
py="$src/.venv/bin/python"
"$py" benchmarks/junkie/public/public_replay.py "$src" "$out"
"$py" benchmarks/junkie/public/contrast.py "$out/records.jsonl" --root "$src" > "$out/contrast.jsonl"
"$py" benchmarks/junkie/public/score_series.py "$out/contrast.jsonl" "$src/kt4/results/dev-02.zip"
"$py" benchmarks/junkie/public/policy.py "$src" "$out" "$out/policy.jsonl"
"$py" benchmarks/junkie/public/policy.py "$src" "$out" "$out/policy.jsonl" --score benchmarks/datasets/agent_eval/dev.jsonl
"$py" benchmarks/junkie/public/report.py "$out/records.jsonl" "$out/policy.jsonl" 03d1d667a9754a0a928ef36e82a5d34f
"$py" benchmarks/junkie/public/check_fix.py "$src" "$out" "$out/policy.jsonl" > "$out/patch.json"
cmp "$out/patch.json" benchmarks/junkie/measurements/series/patch.json
"$py" benchmarks/junkie/public/check_new.py "$src" > "$out/original.jsonl"
"$py" benchmarks/junkie/public/check_new.py "$src" --patched > "$out/patched.jsonl"
"$py" benchmarks/junkie/public/check_new.py "$src" --score "$out"
```

`check_fix.py` копирует проверенные исходники во временную папку. После применения патча сверяет хеш изменённой версии, запускает Junkie и вызывает его `score_search`. Оценщик сверяет итог с прогнозом замены по каждому запуску. Подготовленный архив и рабочий код агента остаются прежними.
