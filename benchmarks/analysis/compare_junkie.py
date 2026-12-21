"""Сопоставление двух заполненных форм. Ответы хранятся у организатора разметки."""
import argparse
import csv
from pathlib import Path

from benchmarks.harness.adapters.junkie_live import TYPES
from benchmarks.harness.common import jsonl
from .real_junkie import DATA, SAMPLE

LABELS = TYPES | {"build_parse_prompt": "prompt", "build_answer_prompt": "prompt",
                  "unknown": "unresolved", "none": "none"}


def read_answers(path):
    answers = {}
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            key = row["card_id"]
            kind, step = row["failure_type"].strip(), row["root_step"].strip()
            if key in answers or LABELS.get(step) != kind or not row["evidence"].strip():
                raise ValueError(f"Проверьте ответ {key} в {path}")
            answers[key] = (kind, step)
    if set(answers) != {f"J{i:02}" for i in range(1, len(SAMPLE) + 1)}:
        raise ValueError(f"Нужны ответы на все карточки в {path}")
    return answers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p3", type=Path)
    parser.add_argument("p4", type=Path)
    args = parser.parse_args()
    if args.p3.samefile(args.p4):
        parser.error("Нужны два разных файла с независимыми ответами")
    try:
        p3, p4 = read_answers(args.p3), read_answers(args.p4)
    except (ValueError, KeyError) as error:
        parser.error(str(error))
    print("Карточка | Трейс | P3 | P4 | Сервис")
    agree = 0
    for i, (case, report) in enumerate(zip(SAMPLE, jsonl(DATA / "predictions.jsonl"), strict=True), 1):
        key = f"J{i:02}"
        service = (report["failure_type"] or "unresolved", report["root_step"] or "unknown")
        print(key, case, "/".join(p3[key]), "/".join(p4[key]), "/".join(service), sep=" | ")
        agree += p3[key] == p4[key]
    print(f"Совпадение вида и шага у P3 и P4, включая совместные отказы от диагноза, {agree}/{len(SAMPLE)}")


if __name__ == "__main__":
    main()
