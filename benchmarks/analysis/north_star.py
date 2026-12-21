"""Замер north-star на holdout: отбор кейсов, комплекты участникам и подсчёт результата.

prepare — отбирает 20 допущенных кейсов по классам, делит режимы между P1 и P2 и собирает папки.
score — считает учтённые минуты и долю верных диагнозов по режимам и проверяет цель §1.1.
"""
import argparse
import csv
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

from benchmarks.harness.adapters.junkie_schema import STEPS, TYPES
from benchmarks.harness.common import SERVICE_EVAL, jsonl, sha256, write_json
from benchmarks.harness.suite import run_id
from benchmarks.analysis.blind import card

PARTICIPANTS = ("P1", "P2")
MODES = ("H0", "service")
MODE_NAMES = {"H0": "без отчёта", "service": "с отчётом"}
PENALTY = 60
CARD_FORMAT = (
    "В карточке текст полей snippet, document_excerpts и system заменён хешем. "
    "Например, snippet_sha256 означает, что поле snippet было в записи запуска. "
    "По хешам можно сравнить значения на разных шагах. Содержание по ним неизвестно."
)
ANSWER_COLUMNS = ["card", "mode", "minutes", "failure_type", "root_step", "comment"]


def quotas(counts, n):
    """Пропорционально размеру класса, остаток — по наибольшей дробной части."""
    total = sum(counts.values())
    exact = {cls: count * n / total for cls, count in counts.items()}
    result = {cls: int(value) for cls, value in exact.items()}
    for cls in sorted(exact, key=lambda c: (-(exact[c] - result[c]), c))[:n - sum(result.values())]:
        result[cls] += 1
    return result


def select(cases, admitted, n, seed):
    pool = [c for c in cases if c["id"] in admitted]
    by_class = {}
    for case in sorted(pool, key=lambda c: c["id"]):
        by_class.setdefault(case["failure_class"], []).append(case["id"])
    rng = random.Random(seed)
    chosen = []
    for cls, k in sorted(quotas({c: len(v) for c, v in by_class.items()}, n).items()):
        chosen += rng.sample(by_class[cls], k)
    return sorted(chosen)


def assign(chosen, classes, seed):
    """Внутри каждого класса режимы чередуются, чтобы у P1 и P2 было по 10 кейсов в каждом режиме."""
    rng = random.Random(seed + 1)
    order = sorted(chosen, key=lambda c: (classes[c], rng.random()))
    first = {case: MODES[i % 2] for i, case in enumerate(order)}
    return {"P1": first, "P2": {case: MODES[1 - MODES.index(mode)] for case, mode in first.items()}}


def public_report(text, number):
    text = re.sub(r"\[Сохранённые значения\]\([^)]*\)", f"Значения — в карточке {number:02}", text)
    return re.sub(r"\n\[Журнал повторов\]\([^)]*\)\n", "\n", text)


def render_cards(cards):
    lines = ["# Карточки замера", "",
             ("Запишите вид сбоя и первый неверный шаг. Поле null обозначает недоступное значение. "
             "Каталоги приведены в формате columns/rows."), ""]
    for number, item in cards:
        lines += [f"## Карточка {number:02}", "", item["complaint"], ""]
        for field in ("session", "metadata", "steps", "final", "source", "index", "code_reference"):
            lines += [f"<details><summary>{field}</summary>", "", "````json",
                      json.dumps(item[field], ensure_ascii=False, indent=1), "````", "", "</details>", ""]
    return "\n".join(lines)


INSTRUCTION = """# Замер времени разбора

Для каждой карточки определите вид сбоя и первый неверный шаг агента. Работайте по порядку номеров.
Ведущий засекает время от открытия карточки до записи ответа.

{card_format}

- Вид сбоя: {types}, `none` (сбоя нет) или `unresolved` (по данным карточки решить нельзя).
- Шаг: {steps}. При `none` и `unresolved` оставьте пустым.
- Карточки с пометкой «с отчётом» решайте, глядя в отчёт сервиса из папки `reports`. Остальные — только по карточке.
- Можно открывать код агента по ссылке из `code_reference` и пользоваться кодовым ассистентом.
  Нельзя обсуждать карточки с другими участниками.

Шаги и виды описаны в `taxonomy.md`. Ответы записывайте в `answers.csv`, минуты заполняет ведущий.
"""


def prepare(args):
    cases = jsonl(args.cases)
    by_id = {c["id"]: c for c in cases}
    summary = json.loads((args.run / "summary.json").read_bytes())
    if sha256(args.cases.read_bytes()) != summary["service_dev_sha256"]:
        raise SystemExit("Набор кейсов не совпадает с прогоном")
    admitted = {p["id"] for p in json.loads((args.run / "preflight.json").read_bytes()) if p["admitted"]}
    chosen = select(cases, admitted, args.n, args.seed)
    plan = assign(chosen, {c: by_id[c]["failure_class"] for c in chosen}, args.seed)
    hashes = json.loads((args.run / "trace-hashes.json").read_bytes())
    reports = args.reports or args.run
    if args.out.exists():
        raise SystemExit("Укажите новую папку")
    key = []
    for k, person in enumerate(PARTICIPANTS):
        folder = args.out / person
        (folder / "reports").mkdir(parents=True)
        order = list(chosen)
        random.Random(args.seed + 10 + k).shuffle(order)
        cards, answers = [], []
        for number, case_id in enumerate(order, 1):
            data = (args.run / "traces" / f"{case_id}.json").read_bytes()
            if sha256(data) != hashes[case_id]:
                raise SystemExit(f"Изменён трейс {case_id}")
            cards.append((number, card(json.loads(data))))
            mode = plan[person][case_id]
            if mode == "service":
                text = (reports / "reports" / "service" / case_id / "report.md").read_text(encoding="utf-8")
                (folder / "reports" / f"card-{number:02}.md").write_text(public_report(text, number), encoding="utf-8")
            answers.append([f"{number:02}", MODE_NAMES[mode], "", "", "", ""])
            key.append({"participant": person, "card": f"{number:02}", "case_id": case_id, "mode": mode,
                        "failure_class": by_id[case_id]["failure_class"]})
        (folder / "cards.md").write_text(render_cards(cards), encoding="utf-8")
        with (folder / "answers.csv").open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream, lineterminator="\n").writerows([ANSWER_COLUMNS, *answers])
        (folder / "README.md").write_text(INSTRUCTION.format(
            card_format=CARD_FORMAT,
            types=", ".join(f"`{t}`" for t in sorted(set(TYPES.values()))),
            steps=", ".join(f"`{s}`" for s in STEPS)), encoding="utf-8")
        (folder / "taxonomy.md").write_text(args.taxonomy.read_text(encoding="utf-8"), encoding="utf-8")
    with (args.out / "key.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(key[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(key)
    write_json(args.out / "selection.json", {
        "cases_sha256": summary["service_dev_sha256"], "run": run_id(args.run.name), "reports": run_id(reports.name),
        "seed": args.seed, "admitted": len(admitted), "selected": chosen,
        "by_class": dict(sorted(Counter(by_id[c]["failure_class"] for c in chosen).items())),
        "quotas_rule": "пропорционально классам допущенных кейсов, остаток по наибольшей дробной части",
    })
    print(f"Отобрано {len(chosen)} из {len(admitted)} допущенных. Ключ: {args.out / 'key.csv'}")


def correct(answer, expected):
    kind = (answer["failure_type"] or "").strip()
    step = (answer["root_step"] or "").strip() or None
    if kind == "unresolved":
        return not expected["score_type_step"]
    return (kind, step) == (expected["failure_type"], expected["root_step"])


def checked_minutes(answer, item):
    card = f"{item['participant']}/{item['card']}"
    mode = item["mode"]
    if answer["mode"] not in (mode, MODE_NAMES[mode]):
        raise SystemExit(f"{card}. Проверьте режим и порядок файлов P1, P2")
    kind = (answer["failure_type"] or "").strip()
    step = (answer["root_step"] or "").strip()
    if kind in ("none", "unresolved"):
        if step:
            raise SystemExit(f"{card}. Для {kind} оставьте шаг пустым")
    elif kind not in TYPES.values() or step not in STEPS:
        raise SystemExit(f"{card}. Укажите вид сбоя и шаг из таксономии")
    try:
        minutes = float(answer["minutes"] or "")
    except ValueError:
        raise SystemExit(f"{card}. Укажите время в минутах") from None
    if not math.isfinite(minutes) or minutes <= 0:
        raise SystemExit(f"{card}. Время должно быть положительным конечным числом")
    return minutes


def score(args):
    expected = {c["id"]: c["expected"] for c in jsonl(args.cases)}
    with args.key.open(encoding="utf-8") as stream:
        key = {(row["participant"], row["card"]): row for row in csv.DictReader(stream)}
    rows = []
    for person, path in zip(PARTICIPANTS, args.answers):
        with path.open(encoding="utf-8-sig") as stream:
            reader = csv.DictReader(stream)
            if not set(ANSWER_COLUMNS[:-1]).issubset(reader.fieldnames or ()):
                raise SystemExit(f"{person}. Проверьте заголовки answers.csv")
            for answer in reader:
                number = (answer["card"] or "").strip().zfill(2)
                item = key.pop((person, number), None)
                if item is None:
                    raise SystemExit(f"{person}/{number}. Неверный номер или повтор карточки")
                minutes = checked_minutes(answer, item)
                good = correct(answer, expected[item["case_id"]])
                rows.append({**item, "minutes": minutes, "answer": [answer["failure_type"], answer["root_step"]],
                             "correct": good, "counted": minutes if good and minutes <= PENALTY else PENALTY})
    if key:
        raise SystemExit("Нет ответов по карточкам: " + ", ".join(f"{p}/{c}" for p, c in sorted(key)))
    result = {}
    for mode in MODES:
        batch = [r for r in rows if r["mode"] == mode]
        result[mode] = {"cases": len(batch), "minutes": sum(r["minutes"] for r in batch),
                        "counted_minutes": sum(r["counted"] for r in batch),
                        "correct": sum(r["correct"] for r in batch)}
    h0, service = result["H0"], result["service"]
    result["target"] = {
        "service_vs_h0": service["counted_minutes"] / h0["counted_minutes"] if h0["counted_minutes"] else None,
        "time_half_of_h0": service["counted_minutes"] <= 0.5 * h0["counted_minutes"],
        "time_at_most_300": service["counted_minutes"] <= 300,
        "accuracy_not_lower": service["correct"] / service["cases"] >= h0["correct"] / h0["cases"],
    }
    result["target"]["met"] = all(v for k, v in result["target"].items() if k != "service_vs_h0")
    result["rows"] = sorted(rows, key=lambda r: (r["case_id"], r["mode"]))
    if args.out:
        write_json(args.out, result)
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, ensure_ascii=False, indent=1))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--cases", type=Path, required=True, help="Набор кейсов прогона")
    p.add_argument("--run", type=Path, required=True, help="Прогон с допуском и трейсами")
    p.add_argument("--reports", type=Path, help="Прогон, из которого берутся отчёты сервиса, по умолчанию --run")
    p.add_argument("--taxonomy", type=Path, default=SERVICE_EVAL / "taxonomy.md")
    p.add_argument("--n", type=int, default=20)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out", type=Path, required=True)
    s = sub.add_parser("score")
    s.add_argument("--cases", type=Path, required=True)
    s.add_argument("--key", type=Path, required=True)
    s.add_argument("answers", type=Path, nargs=2, help="answers.csv участников P1 и P2")
    s.add_argument("--out", type=Path)
    args = parser.parse_args()
    prepare(args) if args.command == "prepare" else score(args)


if __name__ == "__main__":
    main()
