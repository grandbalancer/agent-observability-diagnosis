"""Диагноз по жалобе, записи вызова и настройкам команды."""

import argparse
import json
from pathlib import Path

from kt3.common import json_bytes, jsonl, write_json

from .core import analyze
from .langfuse import fetch
from .model import cache, client
from .project import Profile, normalize
from .report import markdown


def prediction(report):
    keys = ("trace_id", "trace_sha256", "status", "root_step", "failure_type", "model_key")
    row = {key: report[key] for key in keys}
    if report["replay"]:
        trial = report["replay"]
        row["replay"] = {k: v for k, v in trial.items() if k not in {"call", "observed", "before_state", "after_state"}}
    return row


def save_batch(reports, args):
    if len({r["trace_id"] for r in reports}) != len(reports):
        raise ValueError("Повторяется ID запуска")
    if args.recorded and any(r["model_key"] is None for r in reports):
        raise ValueError("Для части трейсов нет сохранённого ответа на этот запрос")
    args.out.mkdir(parents=True, exist_ok=True)
    temporary = args.out / "predictions.jsonl.part"
    with temporary.open("wb") as out:
        for report in reports:
            out.write(json_bytes(prediction(report)) + b"\n")
    temporary.replace(args.out / "predictions.jsonl")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    data = parser.add_mutually_exclusive_group(required=True)
    data.add_argument("--input", type=Path)
    data.add_argument("--langfuse", help="ID или ссылка на трейс агента")
    parser.add_argument("--env", type=Path, default=Path(".env"), help="Настройки Langfuse")
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--model-config", type=Path, help="Настройки модели для --live")
    parser.add_argument("--runner", type=Path, help="Локальный скрипт для повтора в тестовой среде")
    parser.add_argument("--complaint", default="")
    parser.add_argument("--out", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--trace")
    mode.add_argument("--batch", action="store_true")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--live", action="store_true", help="Передать выбранные поля и код модели")
    source.add_argument("--recorded", type=Path)
    args = parser.parse_args()
    if args.langfuse and (args.batch or args.trace):
        parser.error("Для --langfuse достаточно ссылки или ID")
    if args.batch and (args.live or args.complaint):
        parser.error("Для пакета сначала запишите ответы командой python -m diagnose.record")
    try:
        profile = Profile.model_validate_json(args.project.read_bytes())
        if args.langfuse:
            rows = [fetch(args.langfuse, args.env)]
        else:
            rows = jsonl(args.input) if args.input.suffix == ".jsonl" else [json.loads(args.input.read_bytes())]
        if args.trace:
            rows = [r for r in rows if normalize(r, profile)["id"] == args.trace]
        if not rows or (len(rows) != 1 and not args.batch):
            parser.error("Для разбора нужен один трейс. Укажите --trace или --batch")
        if args.recorded and not args.recorded.is_file():
            parser.error("Файл ответов не найден")
        records = cache(args.recorded) if args.recorded else None
        model = client(args.model_config) if args.live else None
        reports = [analyze(r, profile, complaint=args.complaint, repo=args.repo, records=records,
                           model=model, runner=args.runner) for r in rows]
        if not args.batch:
            report = reports[0]
            text = markdown(report, profile)
            write_json(args.out / "report.json", report)
            (args.out / "report.md").write_text(text, encoding="utf-8")
            print(text, end="")
            return
        save_batch(reports, args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
