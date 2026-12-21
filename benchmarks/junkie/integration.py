"""Локальный повтор Junkie для CLI и общего диагноста."""

from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from multiprocessing import get_context
from pathlib import Path
from threading import current_thread, main_thread
from typing import Literal

from pydantic import BaseModel

from diagnose.hooks import Finding, Inspection
from benchmarks.harness.adapters.junkie_live import PURPOSES
from benchmarks.harness.runtime import ToolError

from . import rank, summary, tool_replay, turion
from .complaints import date_test, proposal, tool_report
from .engine import Engine
from .investigate import investigate
from .plan import cached, get_plan, jobs
from .search import filter_checks
from .traces import from_record, lookup, pick


class Options(BaseModel, extra="forbid"):
    code: Path
    corpus: Path
    archives: Path | None = None
    version: Literal["01", "02"] | None = None
    year_policy: Literal["current", "unknown"] = "unknown"
    cache_dirs: list[Path] = []


@lru_cache(maxsize=2)
def engine_for(commit, code, corpus):
    if not code:
        return None
    if commit == tool_replay.COMMIT:
        return tool_replay.ToolReplay(code / "full-01", corpus)
    return Engine(code, corpus)


def responses(directories):
    if not directories:
        return cached(), rank.recorded(), turion.recorded()
    plans, scores, judge = {}, {}, {}
    for path in directories:
        plans.update(cached(path / "plans.jsonl"))
        scores.update(rank.recorded(path / "ranks.jsonl"))
        judge.update(turion.recorded(path / "turion.jsonl"))
    return plans, scores, judge


def review(trace, engine, *, complaint="", year_policy="unknown", cache_dirs=(),
           expected_doc=None, planner=None, scorer=None, judge=None):
    if isinstance(engine, tool_replay.ToolReplay):
        if planner or expected_doc:
            raise ValueError("В full-01 доступна только проверка инструмента без вызова модели и подстановки ID")
        report = tool_report(trace, engine, year_policy, complaint)
        return report, summary.search_markdown(trace, report)

    plans, scores, saved_judge = responses(cache_dirs)
    try:
        plan = get_plan(trace, plans, complaint, planner() if planner else None)
    except (ToolError, ValueError):
        plan = get_plan(trace, plans, complaint)
        plan["fallback"] = True
    report = investigate(trace, engine, plan, scores, complaint=complaint, expected_doc=expected_doc,
                         year_policy=year_policy, scorer=scorer, judge=judge or saved_judge, review_changes=True)
    if report["before"]:
        report["date_test"] = date_test(engine, report)
        if not report["findings"]:
            report["filter_checks"] = filter_checks(trace, engine, report["before"])
    if plan.get("fallback"):
        report["missing"].append("Sol недоступна, использовали сохранённые ответы при наличии")
    if len(plan["calls"]) < len(list(jobs(trace, complaint))):
        report["missing"].append("Для нового плана запроса нужен запуск с --live")
    return report, summary.markdown(trace, report)


def common_trace(trace):
    # Junkie записывает модель и инструменты в два разных массива.
    steps = []
    for item in trace["model_steps"]:
        inputs = dict(item.get("input", {}))
        if "candidates" in inputs:
            inputs["candidates"] = [pick(c, ("doc_id",)) for c in inputs["candidates"]]
        steps.append({"name": PURPOSES[item["purpose"]], "input": inputs, "output": item.get("output"),
                          "error": bool(item.get("error") or item.get("invalid_field"))})
    for call in trace["calls"]:
        output = pick(call, ("status", "error_code", "filename_fallback"))
        output.update(call.get("output", {}))
        steps.append({"name": call["name"], "input": call["arguments"], "output": output, "error": call["status"] == "error"})
    order = ("metadata", "parse_query", "search_documents", "choose", "get_document")
    steps.sort(key=lambda s: order.index(s["name"]))
    final = trace["final"]
    steps.append({"name": "answer", "input": None, "output": final, "error": final["status"] == "error"})
    return {"trace_id": trace["trace_id"], "metadata": {"git_sha": trace["metadata"]["run_git_commit"]},
                "steps": steps, "query": trace["session"]["query"], "final": final}


# Часть этапов видна только по данным, поступившим на следующий вызов.
SOURCE = {
    "build_parse_prompt": ("parse_query", "input"),
    "search_arguments": ("search_documents", "input"),
    "build_answer_prompt": ("choose", "input"),
    "search_documents.rank": ("search_documents", "output"),
    "metadata": ("search_documents", "input"),
}


def findings(steps, report):
    root = report["root_step"]
    if not root:
        return []
    item = next(f for f in report["findings"] if f["step"] == root and f["status"] == "probable")
    name, field = SOURCE.get(root, (root, "output"))
    indices = [i for i, step in enumerate(steps) if step["name"] == name]
    if not indices:
        return []
    i = indices[0]
    path = item["evidence"].get("path", "")
    if path.startswith("/calls/"):
        tools = [j for j, s in enumerate(steps) if s["name"] in ("search_documents", "get_document")]
        i = tools[int(path.split("/")[2])]
    elif steps[indices[-1]]["error"]:
        i = indices[-1]
    if root == "search_documents.rank" and "result_doc_ids" not in steps[i]["output"]:
        field = "input"
    return [Finding(i + 1, root, f"/steps/{i}/{field}", item["reason"], item["next"])]


def inspection(trace, code, corpus, cache_dirs, year_policy, complaint):
    engine = engine_for(trace["metadata"]["run_git_commit"], code, corpus)
    report, details = review(trace, engine, complaint=complaint, year_policy=year_policy, cache_dirs=cache_dirs)
    row = common_trace(trace)
    facts = pick(report, ("status", "root_step", "references", "search", "filter_checks", "year_policy"))
    facts["original"] = trace["final"]
    if report.get("date_test"):
        facts["date_test"] = report["date_test"]
    if report.get("target"):
        facts["target"] = pick(report["target"], ("basis", "ids"))
    if report.get("before") or "divergence" in report:
        facts["replay_matched"] = bool(report["before"])
    if trial := proposal(report):
        facts["change"] = {"kind": trial["kind"], "effect": trial["effect"], "fields": trial.get("change", {}),
                               "after": pick(trial["after"], ("action", "result_doc_ids", "has_more"))}
        before = trace["final"].get("result_doc_ids")
        after = trial["after"].get("result_doc_ids")
        query = trial.get("change", {}).get("query")
        if query and isinstance(before, list) and isinstance(after, list):
            candidate = next((f["evidence"].get("candidate") for f in report["findings"]
                              if f["step"] == report["root_step"]), None)
            facts["comparison"] = [
                {"label": "Исходный запрос", "input": trace["session"]["query"], "values": before},
                {"label": "После изменения запроса", "input": query, "values": after, "focus": candidate},
            ]
    return Inspection(row, findings(row["steps"], report), report.get("missing", []), details, facts)


class Adapter:
    def __init__(self, options: dict, base: Path):
        config = Options.model_validate(options)
        self.archives = (base / config.archives).resolve() if config.archives else None
        self.version = config.version
        self.code = (base / config.code).resolve()
        self.corpus = (base / config.corpus).resolve()
        self.cache_dirs = [(base / path).resolve() for path in config.cache_dirs]
        self.year_policy = config.year_policy
        self.worker = ProcessPoolExecutor(max_workers=1, mp_context=get_context("spawn"))

    def inspect(self, row: dict | None, *, trace_id: str | None, complaint: str) -> Inspection:
        if row is not None and trace_id is None:
            trace = from_record(row)
        elif row is None and trace_id and self.archives:
            trace = lookup(self.archives, trace_id, self.version)
        else:
            raise ValueError("Укажите запись Junkie либо ID и каталог локальных архивов")
        args = trace, self.code, self.corpus, self.cache_dirs, self.year_policy, complaint
        if current_thread() is main_thread():
            return inspection(*args)
        # Service.query использует SIGALRM. В потоке HTTP его установить нельзя.
        return self.worker.submit(inspection, *args).result()
