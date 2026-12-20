"""Разобрать один запрос Junkie и сохранить отчёт с доказательствами."""

import argparse
import sys
from functools import partial
from subprocess import SubprocessError
from pathlib import Path

from kt3.common import write_json
from kt3.runtime import ToolError
from . import rank, summary, turion
from .diagnose import diagnose
from .plan import cached, get_plan, jobs
from .engine import Engine
from .report import markdown
from .suggest import ask, client
from .traces import load, read, select


def arguments():
    parser = argparse.ArgumentParser(
        description=__doc__, epilog="Настройки Junkie в pilot/settings.json. Для другого агента укажите --project."
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="запись с полями run, session, row")
    source.add_argument("--archives", type=Path)
    parser.add_argument("--trace", help="ID запроса, ID разбора или ссылка из Langfuse")
    parser.add_argument("--version", choices=("01", "02"))
    parser.add_argument("--complaint", default="")
    parser.add_argument("--expected-doc", help="ID файла, который явно назвал пользователь")
    parser.add_argument("--code", type=Path)
    parser.add_argument("--corpus", type=Path)
    parser.add_argument("--cache-dir", type=Path, help="Планы и оценки карточек из сохранённого прогона")
    model = parser.add_mutually_exclusive_group()
    model.add_argument("--recorded", type=Path)
    model.add_argument("--live", action="store_true", help="отправить поля запроса и жалобу в CLIProxyAPI")
    parser.add_argument("--year-policy", choices=("current", "unknown"), default="unknown")
    parser.add_argument("--bge", type=Path, help="локальный снимок BAAI/bge-reranker-v2-m3")
    parser.add_argument("--python", default=sys.executable, help="интерпретатор с torch и transformers")
    parser.add_argument("--turion", type=Path, help="файл весов Turion Jev 0.8B Q4_K_M")
    parser.add_argument("--turion-python", default=sys.executable, help="интерпретатор с llama-cpp-python")
    parser.add_argument("--include-text", action="store_true", help="оставить фрагменты в локальном trace.json")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if bool(args.code) != bool(args.corpus):
        parser.error("Для повтора нужны и код, и корпус")
    if bool(args.archives) != bool(args.trace) or args.input and args.version:
        parser.error("Укажите --input либо --archives и --trace")
    if args.expected_doc and not args.code:
        parser.error("Для проверки файла нужен локальный повтор")

    if args.recorded and (args.cache_dir or args.bge or args.turion or args.year_policy != "unknown"):
        parser.error("--recorded запускает первую версию диагностики")
    return parser, args


def source_trace(args):
    if args.input:
        return read(args.input)
    key = args.trace.strip()
    versions = ("02", "01") if "/" in key or len(key) == 32 else ("02",)
    if args.version:
        versions = (args.version,)
    traces = [t for version in versions for t in load(args.archives, version)]
    return select(traces, key)


def analyze(trace, engine, args):
    from .complaints import date_test, tool_report
    from .tool_replay import ToolReplay

    if isinstance(engine, ToolReplay):
        if args.recorded or args.live or args.expected_doc:
            raise ValueError("В full-01 доступна только проверка инструмента без вызова модели и подстановки ID")
        report = tool_report(trace, engine, args.year_policy, args.complaint)
        return report, summary.search_markdown(trace, report)
    if args.recorded:
        proposal, usage = ask(client(args.recorded), trace, "")
        report = diagnose(trace, args.complaint, engine, proposal, args.expected_doc)
        report.update(usage=usage, model_saw_complaint=False)
        return report, markdown(trace, report)

    from .investigate import investigate
    from .search import filter_checks

    plans = cached(args.cache_dir / "plans.jsonl") if args.cache_dir else cached()
    scores = rank.recorded(args.cache_dir / "ranks.jsonl") if args.cache_dir else rank.recorded()
    try:
        plan = get_plan(trace, plans, args.complaint, client() if args.live else None)
    except (ToolError, ValueError):
        plan = get_plan(trace, plans, args.complaint)
        plan["fallback"] = True
    scorer = partial(rank.local, model_path=args.bge, python=args.python) if args.bge else None
    judge = turion.recorded(args.cache_dir / "turion.jsonl") if args.cache_dir else turion.recorded()
    if args.turion:
        judge = partial(turion.local, model_path=args.turion, python=args.turion_python)
    report = investigate(trace, engine, plan, scores, complaint=args.complaint,
                         expected_doc=args.expected_doc, year_policy=args.year_policy, scorer=scorer, judge=judge,
                         review_changes=True)
    if report["before"]:
        report["date_test"] = date_test(engine, report)
        if not report["findings"]:
            report["filter_checks"] = filter_checks(trace, engine, report["before"])
    if plan.get("fallback"):
        report["missing"].append("Sol недоступна, использовали сохранённые ответы при наличии")
    if len(plan["calls"]) < len(list(jobs(trace, args.complaint))):
        report["missing"].append("Для нового плана запроса нужен запуск с --live")
    return report, summary.markdown(trace, report)


def main():
    if any(arg == "--project" or arg.startswith("--project=") for arg in sys.argv[1:]):
        from diagnose.__main__ import main as project_main

        return project_main()
    parser, args = arguments()
    try:
        trace = source_trace(args)
        from . import tool_replay

        if args.code and trace["metadata"]["run_git_commit"] == tool_replay.COMMIT:
            engine = tool_replay.ToolReplay(args.code / "full-01", args.corpus)
        else:
            engine = Engine(args.code, args.corpus) if args.code else None
        report, text = analyze(trace, engine, args)
    except (ValueError, OSError, SubprocessError, ToolError) as exc:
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
