"""Диагноз по жалобе, записи вызова и настройкам команды."""

import argparse
from pathlib import Path

from .common import json_bytes, write_text
from .langfuse import fetch
from .service import Project, read_rows, save_report
from .view import html


def prediction(report):
    keys = ("trace_id", "trace_sha256", "status", "root_step", "failure_type", "model_key")
    row = {key: report[key] for key in keys}
    if report["replay"]:
        trial = report["replay"]
        omit = {"call", "observed", "before_state", "after_state"}
        if "checks_after" not in trial:
            omit.add("review_final")
        row["replay"] = {k: v for k, v in trial.items() if k not in omit}
    if report.get("verification"):
        row["verification"] = report["verification"]
    return row


def save_batch(reports, args, project):
    if len({r["trace_id"] for r in reports}) != len(reports):
        raise ValueError("Повторяется ID запуска")
    if project.records is not None and any(r["model_key"] is None for r in reports):
        raise ValueError("Для части трейсов нет сохранённого ответа на этот запрос")
    lines = "".join(json_bytes(prediction(report)).decode() + "\n" for report in reports)
    write_text(args.out / "predictions.jsonl", lines)
    decisions = ({"trace_id": r["trace_id"], **r["model_decision"]} for r in reports if "model_decision" in r)
    write_text(args.out / "decisions.jsonl", "".join(json_bytes(d).decode() + "\n" for d in decisions))
    write_text(args.out / "report.html", html(reports, project.profile))


def run(project, args):
    if args.save_response:
        project = project.with_recording(args.out)
    if args.langfuse:
        rows = [fetch(args.langfuse, args.env)]
    elif not args.input and args.trace:
        return [project.analyze(trace_id=args.trace, complaint=args.complaint, failed_check=args.failed_check)]
    elif path := args.input or project.traces:
        rows = read_rows(path)
        if args.trace:
            rows = [project.select(rows, args.trace)]
    else:
        raise ValueError("Укажите --input, --trace или --langfuse")
    if not rows or (len(rows) != 1 and not args.batch):
        raise ValueError("Для разбора нужен один трейс. Укажите --trace или --batch")
    return [project.analyze(row, complaint=args.complaint, failed_check=args.failed_check) for row in rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    data = parser.add_mutually_exclusive_group()
    data.add_argument("--input", type=Path)
    data.add_argument("--langfuse", help="ID или ссылка на трейс агента")
    parser.add_argument("--env", type=Path, default=Path(".env"), help="Настройки Langfuse")
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--model-config", type=Path, help="Настройки модели для --live")
    parser.add_argument("--runner", type=Path, help="Локальный скрипт для повтора в тестовой среде")
    parser.add_argument("--complaint", default="")
    parser.add_argument("--failed-check", action="store_true", help="Независимая проверка уже выявила сбой")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--save-response", action="store_true", help="Сохранить ответ модели для повтора на диске")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--trace")
    mode.add_argument("--batch", action="store_true")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--live", action="store_true", help="Передать выбранные поля и код модели")
    source.add_argument("--recorded", type=Path)
    args = parser.parse_args()
    if args.langfuse and (args.batch or args.trace):
        parser.error("Для --langfuse достаточно ссылки или ID")
    if args.model_config and not args.live:
        parser.error("Для запроса к модели добавьте --live")
    try:
        project = Project.load(args.project, repo=args.repo, runner=args.runner, recorded=args.recorded,
                               model_config=args.model_config, live=args.live)
        if args.batch and getattr(project.adapter, "live", False):
            parser.error("Для пакетной проверки отключите модель в настройках адаптера")
        if args.batch and project.model is not None:
            parser.error("Для пакета сначала запишите ответы командой python -m diagnose.record")
        reports = run(project, args)
        if args.batch:
            save_batch(reports, args, project)
        else:
            save_report(reports[0], project.profile, args.out)
            print((args.out / "report.md").read_text(encoding="utf-8"), end="")
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
