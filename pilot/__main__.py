"""Разобрать один запрос Junkie и сохранить отчёт с доказательствами."""

import argparse
from pathlib import Path

from kt3.common import write_json
from kt3.runtime import ToolError
from .diagnose import diagnose
from .engine import Engine
from .report import markdown
from .suggest import ask, client
from .traces import load, read, select


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="запись с полями run, session, row")
    source.add_argument("--archives", type=Path)
    parser.add_argument("--trace", help="ID запроса, ID разбора или ссылка из Langfuse")
    parser.add_argument("--version", choices=("01", "02"))
    parser.add_argument("--complaint", default="")
    parser.add_argument("--expected-doc", help="ID файла, который явно назвал пользователь")
    parser.add_argument("--code", type=Path)
    parser.add_argument("--corpus", type=Path)
    model = parser.add_mutually_exclusive_group()
    model.add_argument("--recorded", type=Path)
    model.add_argument("--live", action="store_true", help="отправить поля запроса и жалобу в CLIProxyAPI")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if bool(args.code) != bool(args.corpus):
        parser.error("Для повтора нужны и код, и корпус")
    if bool(args.archives) != bool(args.trace) or args.input and args.version:
        parser.error("Укажите --input либо --archives и --trace")
    if args.expected_doc and not args.code:
        parser.error("Для проверки файла нужен локальный повтор")

    try:
        if args.input:
            trace = read(args.input)
        else:
            key = args.trace.strip()
            versions = ("02", "01") if "/" in key or len(key) == 32 else ("02",)
            if args.version:
                versions = (args.version,)
            traces = [t for version in versions for t in load(args.archives, version)]
            trace = select(traces, key)
        proposal = usage = model_error = None
        if args.live or args.recorded:
            complaint = args.complaint if args.live else ""
            try:
                proposal, usage = ask(client(args.recorded), trace, complaint)
            except (ToolError, ValueError):
                if args.recorded:
                    raise
                model_error = "Гипотеза Sol недоступна. Проверьте подключение и ответ модели"
        engine = Engine(args.code, args.corpus) if args.code else None
        report = diagnose(trace, args.complaint, engine, proposal, args.expected_doc)
    except (ValueError, OSError, ToolError) as exc:
        parser.error(str(exc))
    if model_error:
        report["missing"].append(model_error)
    if usage:
        report["usage"] = usage
        report["model_saw_complaint"] = bool(complaint)
    text = markdown(trace, report)
    if args.out:
        write_json(args.out / "trace.json", trace)
        write_json(args.out / "report.json", report)
        (args.out / "report.md").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
