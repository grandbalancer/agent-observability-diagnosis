"""Сценарная оценка времени по карточкам и уже записанным решениям Sol."""

import argparse
import csv
import json
import math
import random
import re
from contextlib import redirect_stdout
from pathlib import Path
from statistics import mean, quantiles
from tempfile import TemporaryDirectory

from benchmarks.harness.common import HARNESS, SEED, SERVICE_EVAL, jsonl, sha256, write_json
from benchmarks.analysis import north_star, simulate
from benchmarks.analysis.blind import card, public
from benchmarks.analysis.north_star import PARTICIPANTS, PENALTY

CASES = SERVICE_EVAL / "holdout" / "holdout-1.4.jsonl"
PILOT = [7, 6, 5, 3, 9]
PAIRS = 10_000
CHECK = {
    "selective": {"confirmed": 0.25, "probable": 0.50, "unresolved": 1},
    "extended": {"confirmed": 0.50, "probable": 0.75, "unresolved": 1},
    "full": {"confirmed": 1, "probable": 1, "unresolved": 1},
}
Row = dict[str, str | int | float | bool]
Times = dict[str, list[float]]


def fields(value):
    if isinstance(value, dict):
        return sum(fields(v) for k, v in value.items() if k != "context")
    if isinstance(value, list):
        return sum(fields(v) for v in value)
    return int(value is not None and value != "")


def volume(item):
    session = item["session"]
    parts = [item["complaint"], session["query"], *(t.get("content", "") for t in session["context"])]
    return fields(item["steps"]) + len(re.findall(r"\w+", " ".join(parts)))


def report_info(path):
    text = path.read_text().split("## Ссылки на доказательства")[0]
    status = re.search(r"^- Статус .*?`(\w+)`", text, flags=re.M)[1]
    text = re.sub(r"\b[0-9a-f]{12,}\b", "", text)
    return status, len(re.findall(r"\w+", text))


def check_cards(folder: Path) -> Path:
    # Восстанавливаем назначение и запросы из исходных трейсов независимо от журнала модели.
    selection = json.loads((folder / "selection.json").read_bytes())
    run = HARNESS / "results" / "holdout-rules"
    reports = HARNESS / "results" / Path(selection["reports"]).name.removeprefix("kt4-")
    with TemporaryDirectory() as temp, redirect_stdout(None):
        rebuilt = Path(temp) / "cards"
        north_star.prepare(argparse.Namespace(cases=CASES, run=run, reports=reports, out=rebuilt,
                                             taxonomy=SERVICE_EVAL / "taxonomy.md", n=20, seed=SEED))
        for path in rebuilt.rglob("*"):
            name = path.relative_to(rebuilt)
            if path.is_file() and path.name != "README.md" and path.read_text() != (folder / name).read_text():
                raise ValueError(f"Не совпал файл {name}")
    return run


def read_inputs(folder: Path, journal: Path) -> list[Row]:
    run = check_cards(folder)
    with (folder / "key.csv").open() as stream:
        key = {(r["participant"], r["card"]): r for r in csv.DictReader(stream)}
    inputs = {p: simulate.cards(folder / p) for p in PARTICIPANTS}
    order = [(p, f"{i:02}") for i in range(1, 21) for p in (PARTICIPANTS if i % 2 else PARTICIPANTS[::-1])]
    rows = []
    for record, (person, number) in zip(jsonl(journal), order, strict=True):
        item = key.pop((person, number))
        report = folder / person / "reports" / f"card-{number}.md"
        body = simulate.request(folder / person, number, inputs[person][number], record.get("explain_format", False))
        mode = "service" if report.exists() else "H0"
        actual = (record["slot"], record["card"], record["mode"], record["model"], record["request_sha256"])
        if (actual != (person, number, mode, simulate.MODEL, sha256(body)) or item["mode"] != mode
                or not 0 < record["seconds"] < math.inf):
            raise ValueError(f"Не совпал запрос {person}, карточка {number}")
        status, words = report_info(report) if report.exists() else ("", 0)
        trace = json.loads((run / "traces" / f"{item['case_id']}.json").read_bytes())
        answer = simulate.Decision.model_validate(record["answer"])
        rows.append(dict(participant=person, card=number, case_id=item["case_id"], mode=item["mode"],
                         volume=volume(card(trace)), status=status, words=words, api_seconds=record["seconds"],
                         failure_type=answer.failure_type, root_step=answer.root_step))
    return sorted(rows, key=lambda r: (r["participant"], r["card"]))


def draw(rows: list[Row]) -> tuple[list[Times], list[Row]]:
    pilot = jsonl(HARNESS / "h0-cards" / "blind_cards.jsonl")
    for item in pilot:
        item["steps"] = {k: public(v) for k, v in item["steps"].items()}
    base = mean(volume(item) for item in pilot)
    scale = {r["case_id"]: math.sqrt(r["volume"] / base) for r in rows}
    rng = random.Random(SEED)
    samples = [{s: [] for s in CHECK} for _ in rows]
    first = []
    for iteration in range(PAIRS):
        pace = {p: rng.uniform(0.85, 1.15) for p in PARTICIPANTS}
        minutes = {k: rng.choice(PILOT) * scale[k] for k in sorted(scale)}
        for row, times in zip(rows, samples):
            speed = pace[row["participant"]]
            work = minutes[row["case_id"]] * speed
            reading = row["words"] / 150 * speed
            for scenario, fractions in CHECK.items():
                times[scenario].append(reading + work * fractions.get(row["status"], 1))
            if iteration == 0:
                first.append(dict(pace=round(speed, 5), full_work_min=round(work, 4), reading_min=round(reading, 4)))
    return samples, first


def spread(values):
    cuts = quantiles(values, n=10, method="inclusive")
    return {f"p{i * 10}": round(cuts[i - 1], 4) for i in (1, 5, 9)}


def counted(minutes, good):
    return min(minutes, PENALTY) if good else PENALTY


def totals(group, scenario):
    times = [s[scenario] for _, s in group]
    costs = [[counted(t, r["correct"]) for t in s[scenario]] for r, s in group]
    return list(map(sum, zip(*times))), list(map(sum, zip(*costs)))


def observed(group):
    return dict(cases=len(group), errors=sum(not r["correct"] for r, _ in group),
                api_seconds=round(sum(r["api_seconds"] for r, _ in group), 4))


def summarize(rows: list[Row], samples: list[Times]) -> dict[str, object]:
    manual = [(r, s) for r, s in zip(rows, samples) if r["mode"] == "H0"]
    assisted = [(r, s) for r, s in zip(rows, samples) if r["mode"] == "service"]
    h0, service = observed(manual), observed(assisted)
    baseline, reference = totals(manual, "full")
    h0.update(active_minutes=spread(baseline), counted_minutes=spread(reference))
    enough_correct = service["errors"] <= h0["errors"]
    for scenario in CHECK:
        raw, adjusted = totals(assisted, scenario)
        ratios = [s / h for h, s in zip(reference, adjusted)]
        service[scenario] = dict(
            active_minutes=spread(raw), counted_minutes=spread(adjusted),
            active_minutes_saved=spread([h - s for h, s in zip(baseline, raw)]),
            service_vs_h0=spread(ratios), accuracy_not_lower=enough_correct,
            within_half=sum(r <= 0.5 for r in ratios),
            within_300=sum(t <= 300 for t in adjusted),
            met=sum(enough_correct and r <= 0.5 and t <= 300 for r, t in zip(ratios, adjusted)))
    return {"pairs": PAIRS, "seed": SEED, "pilot_minutes": PILOT, "model": simulate.MODEL,
            "target": {"max_ratio": 0.5, "max_counted_minutes": 300, "accuracy_not_lower": True},
            "H0": h0, "service": service}


def save_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cards", type=Path, required=True)
    parser.add_argument("--journal", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = read_inputs(args.cards, args.journal)
    samples, first = draw(rows)
    expected = {r["id"]: r["expected"] for r in jsonl(CASES)}
    cards, example = [], []
    for row, times, sample in zip(rows, samples, first):
        row["correct"] = north_star.correct(row, expected[row["case_id"]])
        cards.append(row.copy())
        example.append(row | sample)
        for name, values in times.items():
            for q, value in spread(values).items():
                cards[-1][f"{name}_min_{q}"] = value
            example[-1][f"{name}_min"] = round(values[0], 4)
            example[-1][f"{name}_counted_min"] = round(counted(values[0], row["correct"]), 4)
    result = summarize(rows, samples)
    result["journal_sha256"] = sha256(args.journal.read_bytes())
    result["reports"] = json.loads((args.cards / "selection.json").read_bytes())["reports"]
    args.out.mkdir(parents=True, exist_ok=True)
    save_csv(args.out / "cards.csv", cards)
    save_csv(args.out / "first-pair.csv", example)
    write_json(args.out / "summary.json", result)
    print(args.out / "summary.json")


if __name__ == "__main__":
    main()
