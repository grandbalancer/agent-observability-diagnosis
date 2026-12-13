"""Разобрать один запрос Junkie и сохранить отчёт с доказательствами."""

import argparse
import sys
from subprocess import CalledProcessError
from pathlib import Path

from kt3.common import write_json
from kt3.runtime import ToolError
from . import rank, summary
from .diagnose import diagnose
from .investigate import investigate
from .plan import cached, get_plan, jobs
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
    parser.add_argument("--year-policy", choices=("current", "unknown"), default="current")
    parser.add_argument("--bge", type=Path, help="локальный снимок BAAI/bge-reranker-v2-m3")
    parser.add_argument("--python", default=sys.executable, help="интерпретатор с torch и transformers")
    parser.add_argument("--include-text", action="store_true", help="оставить фрагменты в локальном trace.json")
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
        engine = Engine(args.code, args.corpus) if args.code else None
        if args.recorded:
            if args.bge or args.year_policy != "current":
                parser.error("--recorded запускает первую версию диагностики")
            proposal, usage = ask(client(args.recorded), trace, "")
            report = diagnose(trace, args.complaint, engine, proposal, args.expected_doc)
            report.update(usage=usage, model_saw_complaint=False)
            text = markdown(trace, report)
        else:
            try:
                plan = get_plan(trace, cached(), args.complaint, client() if args.live else None)
            except (ToolError, ValueError):
                plan = get_plan(trace, cached(), args.complaint)
                plan["fallback"] = True
            scorer = None
            if args.bge:
                def scorer(items):
                    return rank.local(items, args.bge, args.python)
            report = investigate(trace, engine, plan, rank.recorded(), complaint=args.complaint,
                                 expected_doc=args.expected_doc, year_policy=args.year_policy, scorer=scorer)
            if plan.get("fallback"):
                report["missing"].append("Sol недоступна, использовали сохранённые ответы при наличии")
            if len(plan["calls"]) < len(list(jobs(trace, args.complaint))):
                report["missing"].append("Для нового плана запроса нужен запуск с --live")
            text = summary.markdown(trace, report)
    except (ValueError, OSError, CalledProcessError, ToolError) as exc:
        parser.error(str(exc))
    if args.out:
        if not args.include_text:
            trace.pop("cards", None)
        write_json(args.out / "trace.json", trace)
        write_json(args.out / "report.json", report)
        (args.out / "report.md").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
