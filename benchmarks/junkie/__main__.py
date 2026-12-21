"""Разобрать один запрос Junkie и сохранить отчёт с доказательствами."""

import argparse
import sys
from functools import partial
from pathlib import Path
from subprocess import SubprocessError

from benchmarks.harness.common import write_json
from benchmarks.harness.runtime import ToolError

from . import rank, tool_replay, turion
from .diagnose import diagnose
from .integration import engine_for, review
from .report import markdown
from .suggest import ask, client
from .traces import lookup, read


def arguments():
    parser = argparse.ArgumentParser(
        description=__doc__, epilog="Настройки Junkie в benchmarks/junkie/settings.json. Для другого агента укажите --project."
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


def analyze(trace, engine, args):
    if args.recorded:
        if isinstance(engine, tool_replay.ToolReplay):
            raise ValueError("В full-01 доступна только проверка инструмента без вызова модели и подстановки ID")
        proposal, usage = ask(client(args.recorded), trace, "")
        report = diagnose(trace, args.complaint, engine, proposal, args.expected_doc)
        report.update(usage=usage, model_saw_complaint=False)
        return report, markdown(trace, report)

    scorer = partial(rank.local, model_path=args.bge, python=args.python) if args.bge else None
    judge = partial(turion.local, model_path=args.turion, python=args.turion_python) if args.turion else None
    return review(trace, engine, complaint=args.complaint, expected_doc=args.expected_doc,
                  year_policy=args.year_policy, cache_dirs=[args.cache_dir] if args.cache_dir else [],
                  planner=client if args.live else None, scorer=scorer, judge=judge)


def main():
    if any(arg == "--project" or arg.startswith("--project=") for arg in sys.argv[1:]):
        from diagnose.__main__ import main as project_main

        return project_main()
    parser, args = arguments()
    try:
        trace = read(args.input) if args.input else lookup(args.archives, args.trace, args.version)
        engine = engine_for(trace["metadata"]["run_git_commit"], args.code, args.corpus)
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
