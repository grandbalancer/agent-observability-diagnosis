# КТ-4. Разметка P3 и P4

P3 и P4 не из команды и не участвуют в замере north-star. Каждый работает отдельно и получает три задания по порядку. Порядок важен: отчёты сервиса из второго задания раскрывают диагнозы dev, поэтому их выдаём только после сдачи первой формы.

| Порядок | Что выдать | Что вернуть |
|---|---|---|
| 1 | [form.html](../datasets/service_eval/annotation/form.html) — 20 слепых карточек dev, правила и таксономия | `labels.csv` из формы |
| 2 | Копия таблицы из [m7-human.md](../harness/m7-human.md) и 10 отчётов с трейсами из `benchmarks/harness/results/sol` | Заполненная таблица: «да» или «нет», поле и значение |
| 3 | Своя папка [P3](junkie/P3) или [P4](junkie/P4): карточки реальных запусков Junkie, каталог и пустая `answers.csv` | `answers.csv` |

На КТ-3 готовность разметчики оценивали по-разному (κ 0,57). Поэтому в форме определение уточнено. `ready` ставится, только если в карточке есть `git_sha`, каталог источника, снимок индекса, а также вход и выход названного корневого шага. Карточки при пересборке формы не изменились.

Комплект для второго задания собираем из корня проекта. В архиве сохраняются ссылки на отчёты и трейсы. Из журнала берём три повтора сервиса для каждого из десяти случаев.

```sh
python3 - <<'PY'
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path("benchmarks/harness")
run = Path("results/sol")
cases = "S02 S07 S08 S09 S15 S16 S18 S36 S43 S50".split()
with ZipFile("m7.zip", "w", ZIP_DEFLATED) as archive:
    archive.write(root / "m7-human.md", "m7-human.md")
    for case in cases:
        for path in (run / "traces" / f"{case}.json", run / "reports/service" / case / "report.md"):
            archive.write(root / path, path)
    rows = (root / run / "predictions.jsonl").read_text().splitlines(keepends=True)
    selected = [line for line in rows if (r := json.loads(line))["id"] in cases and r["mode"] == "service"]
    archive.writestr(str(run / "predictions.jsonl"), "".join(selected))
PY
```

## Сбор

Формы участников сохраняем под их ролью: `labels_P3.csv`, `labels_P4.csv`, `m7_P3.md`, `m7_P4.md`, `junkie_P3.csv`, `junkie_P4.csv`.

```sh
python3 benchmarks/datasets/service_eval/scripts/agreement.py labels_P3.csv labels_P4.csv .venv/agreement-P3-P4.json
uv run python -m benchmarks.analysis.compare_junkie junkie_P3.csv junkie_P4.csv
```

1. Согласие P3 и P4 по виду, шагу и готовности сравниваем с КТ-3 (A и B). Расхождения разбираем с привязкой к карточке и записываем в `adjudication.jsonl`.
2. По M7 считаем число обоснованных выводов у каждого проверяющего и после разбора расхождений. Цель §3.1 — не меньше 9 из 10.
3. Ответы по реальным трейсам Junkie сводим в таблицу [real-junkie.md](real-junkie.md). Совпадение двух `unresolved` означает согласие о нехватке данных, а не верную локализацию.

Итоги переносим в §7.1 и §8.3 design doc.

## Результат

Пока есть [проверка двумя экземплярами модели](simulation/README.md). Ответы людей по этому протоколу собираем отдельно. Для сверки новых отчётов замените `results/sol` на `results/defense-dev` в команде упаковки и в копии формы M7. Все десять номеров сохраняются.
