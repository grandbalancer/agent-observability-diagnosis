"""Локальный повтор Junkie для CLI и общего диагноста."""

import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache, partial
from math import isfinite
from multiprocessing import get_context
from pathlib import Path
from subprocess import SubprocessError
from threading import current_thread, main_thread
from typing import Literal

from pydantic import BaseModel, StrictBool

from diagnose.hooks import Finding, Inspection
from benchmarks.harness.adapters.junkie_live import PURPOSES
from benchmarks.harness.common import JUNKIE_COMMIT, sha256
from benchmarks.harness.runtime import ToolError

from . import rank, summary, tool_replay, turion
from .complaints import date_test, proposal, tool_report
from .engine import Engine
from .explanation import local_excerpt, reproduction, search_checks
from .investigate import investigate
from .plan import cached, get_plan, jobs
from .prepare import FILES
from .search import filter_checks
from .suggest import client
from .traces import from_record, lookup, pick, read


class Options(BaseModel, extra="forbid"):
    code: Path
    corpus: Path
    archives: Path | None = None
    recordings: dict[str, Path] = {}
    version: Literal["01", "02"] | None = None
    domain: str = ""
    include_excerpt: StrictBool = False
    year_policy: Literal["current", "unknown"] = "unknown"
    cache_dirs: list[Path] = []
    live: StrictBool = False
    bge: Path | None = None
    python: Path | None = None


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


def review(trace, engine, *, complaint="", year_policy="unknown", cache_dirs=(), domain="",
           expected_doc=None, planner=None, scorer=None, judge=None):
    if isinstance(engine, tool_replay.ToolReplay):
        if planner or expected_doc:
            raise ValueError("В full-01 доступна только проверка инструмента без вызова модели и подстановки ID")
        report = tool_report(trace, engine, year_policy, complaint)
        return report, summary.search_markdown(trace, report)

    plans, scores, saved_judge = responses(cache_dirs)
    requested = len(list(jobs(trace, complaint)))
    try:
        model = planner() if planner and requested else None
    except (ToolError, ValueError, OSError):
        model = None
    plan = get_plan(trace, plans, complaint, model, domain=domain)
    if planner and requested and model is None:
        plan["fallback"] = True
    report = investigate(trace, engine, plan, scores, complaint=complaint, expected_doc=expected_doc,
                         year_policy=year_policy, scorer=scorer, judge=judge or saved_judge, review_changes=True)
    if report["before"]:
        report["date_test"] = date_test(engine, report)
        if not report["findings"]:
            report["filter_checks"] = filter_checks(trace, engine, report["before"])
    if plan.get("fallback"):
        report["missing"].append("Не удалось получить весь план от Sol. Недостающие ответы искали в записях")
    if len(plan["calls"]) < requested:
        if planner:
            report["missing"].append("Для части плана нет ни ответа модели, ни подходящей записи")
        else:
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


def local_scores(scorer, items):
    # Пустая оценка оставляет сравнение открытым. Причину укажет search_findings.
    try:
        scores = scorer(items)
    except (OSError, ValueError, SubprocessError):
        return {}
    if not isinstance(scores, dict) or scores.keys() != items.keys():
        return {}
    if any(type(value) not in (int, float) or not isfinite(value) for value in scores.values()):
        return {}
    return scores


def search_sources(engine):
    # Это проверенная копия кода, с которой прошёл повтор. Пути не берём из трейса.
    windows = {"junkie/archive.py": (171, 268), "junkie/service.py": (179, 285), "junkie/rules.py": (46, 64),
               "junkie/prompts/query.txt": (1, 33)}
    sources = {}
    for name, (start, end) in windows.items():
        raw = (Path(engine.folder.name) / "src" / name).read_bytes()
        if sha256(raw) != FILES[name]:
            raise ValueError("Версия исходного файла изменилась после повтора")
        sources[name] = {"sha256": FILES[name], "start": start, "lines": raw.decode().splitlines()[start - 1:end]}
    return sources


def search_observations(trace, before):
    calls = trace["calls"]
    if not before or len(calls) != 1 or calls[0]["name"] != "search_documents":
        return {}
    args = calls[0]["arguments"]
    plan = trace["spans"].get("parse_query", {}).get("output") or {}
    notes = {}
    if plan.get("query") == args.get("query") and plan.get("filters", {}) == args.get("filters"):
        notes["parse_query"] = {
            "outcome": "Параметры дошли до поиска",
            "observation": f"Поиск получил строку «{args['query']}» и те же фильтры, которые выбрал агент.",
        }
    attempts = before["attempts"]
    if len(attempts) == 1 and attempts[0]["ids"] == trace["final"].get("result_doc_ids"):
        notes["answer"] = {
            "outcome": "Выдача совпала с ответом",
            "observation": "В ответ попали те же файлы и в том же порядке, что при повторе исходного поиска."
                           if attempts[0]["ids"] else "Поиск и итоговый ответ вернули пустые списки.",
        }
    return notes


def inspection(trace, code, corpus, cache_dirs, year_policy, complaint, live=False, scorer=None, domain="",
               include_excerpt=False):
    engine = engine_for(trace["metadata"]["run_git_commit"], code, corpus)
    planner = client if live and not isinstance(engine, tool_replay.ToolReplay) else None
    report, details = review(trace, engine, complaint=complaint, year_policy=year_policy,
                             cache_dirs=cache_dirs, planner=planner, domain=domain,
                             scorer=partial(local_scores, scorer) if scorer else None)
    row = common_trace(trace)
    facts = pick(report, ("status", "root_step", "references", "search", "filter_checks", "year_policy"))
    plan = report.get("plan", {})
    facts["planner"] = pick(plan, ("fallback", "query_only", "rate_limit"))
    facts["planner"]["calls"] = [
        dict(pick(call, ("name", "model", "input_tokens", "output_tokens")), source=call.get("source", "recorded"))
        for call in plan.get("calls", [])
    ]
    facts["original"] = trace["final"]
    facts["user_query"] = trace["session"]["query"]
    if model := trace.get("agent_model"):
        facts["agent_model"] = model
    if report.get("date_test"):
        facts["date_test"] = report["date_test"]
    if report.get("target"):
        facts["target"] = pick(report["target"], ("basis", "ids"))
    if report.get("before") or "divergence" in report:
        facts["replay_matched"] = bool(report["before"])
    trial = proposal(report) if report.get("before") else None
    if trial:
        facts["change"] = {"kind": trial["kind"], "effect": trial["effect"], "fields": trial.get("change", {}),
                               "after": pick(trial["after"], ("action", "result_doc_ids", "has_more"))}
        before = trace["final"].get("result_doc_ids")
        after = trial["after"].get("result_doc_ids")
        original = next((call["arguments"].get("query") for call in trace["calls"]
                         if call["name"] == "search_documents"), None)
        query = trial.get("change", {}).get("query")
        if query and original is not None and original != query and isinstance(before, list) and isinstance(after, list):
            evidence = next(f["evidence"] for f in report["findings"]
                            if f["step"] == report["root_step"] and f["status"] == "probable")
            candidate = evidence.get("candidate")
            if candidate in after:
                if path := engine.archive.documents.get(candidate, {}).get("path"):
                    facts["candidate_file"] = Path(path).name
                if "old_terms" in evidence and "new_terms" in evidence:
                    old = evidence["old_terms"]
                    facts["matched_terms"] = {"before": old, "after": sorted(set(old) | set(evidence["new_terms"]))}
            facts["comparison"] = [
                {"label": "Исходный запрос", "input": original, "values": before},
                {"label": "После изменения запроса", "input": query, "values": after, "focus": candidate},
            ]
    sources = {}
    if facts.get("replay_matched") and isinstance(engine, Engine):
        facts["corpus_commit"] = JUNKIE_COMMIT
        if any(c["name"] == "search_documents" for c in trace["calls"]):
            sources = search_sources(engine)
            facts["step_observations"] = search_observations(trace, report["before"])
        if not trial:
            facts["trials"] = [{"kind": t["kind"], "query": t["change"]["query"], "ids": t["ids"]}
                               for t in report["trials"] if t["kind"] == "mixed" and t.get("ids") is not None]
        if trial and (checks := search_checks(engine, trace, facts)):
            # В открытом корпусе показываем названия только реально выданных файлов.
            ids = checks["before"]["ids"] + checks["after"]["ids"]
            checks["filenames"] = {i: Path(engine.archive.documents[i]["path"]).name for i in dict.fromkeys(ids)}
            checks["query_after"] = trial["change"]["query"]
            checks["code"] = {
                "junkie/service.py:199": "Планировщик получает запрос, время, часовой пояс и историю. "
                                         "Языки документов ему не передаются.",
                "junkie/service.py:275": "Агент берёт строку поиска из плана.",
                "junkie/rules.py:50": "Функция tokenize приводит слова к основам.",
                "junkie/archive.py:262": "В выдачу попадают только документы с положительной оценкой.",
            }
            if trial.get("logits"):
                for side, scores in zip(("before", "after"), trial["logits"]):
                    checks[side]["bge"] = {k: round(v, 3) for k, v in scores.items()}
            facts["search_checks"] = checks
            # Владелец нужен для локального повтора. В запрос к модели его не добавляем.
            facts["fixture_id"] = trace["metadata"]["fixture_id"]
            facts["reproduction"] = reproduction(checks, trace["metadata"]["user_id"])
            if not checks["before"]["matches"] and checks["after"]["matches"]:
                facts["cause"] = {
                    "explanation": "Ни одна основа из исходного запроса не встретилась в индексе этого файла. "
                                   "Поиск присвоил ему нулевой балл и исключил до сортировки.",
                    "limitation": "В повторе мы сами задали новую строку поиска. Сможет ли планировщик "
                                  "сформировать её после правки, покажет новый запуск агента.",
                }
            if include_excerpt and (excerpt := local_excerpt(engine, checks)):
                facts["excerpt"] = excerpt
    return Inspection(row, findings(row["steps"], report), report.get("missing", []), details, facts,
                      sources=sources, allow_review=not plan.get("rate_limit"))


class Adapter:
    replay = True
    uses_code = True

    def __init__(self, options: dict, base: Path):
        config = Options.model_validate(options)
        self.live = config.live
        self.model_name = "gpt-6.2-sol" if self.live else None
        python = str(base / config.python) if config.python else sys.executable
        self.scorer = partial(rank.local, model_path=base / config.bge, python=python) if config.bge else None
        self.archives = (base / config.archives).resolve() if config.archives else None
        self.recordings = {key: base / path for key, path in config.recordings.items()}
        self.version = config.version
        self.code = (base / config.code).resolve()
        self.corpus = (base / config.corpus).resolve()
        self.cache_dirs = [(base / path).resolve() for path in config.cache_dirs]
        self.year_policy = config.year_policy
        self.domain = config.domain
        self.include_excerpt = config.include_excerpt
        self.worker = ProcessPoolExecutor(max_workers=1, mp_context=get_context("spawn"))

    def by_id(self, trace_id):
        if trace_id in self.recordings:
            trace = read(self.recordings[trace_id])
            if trace["trace_id"] != trace_id:
                raise ValueError("ID в записи не совпал с настройкой проекта")
            return trace
        if not self.archives:
            raise ValueError("Для поиска по ID нужен каталог локальных архивов")
        return lookup(self.archives, trace_id, self.version)

    def sample(self, trace_id: str) -> dict:
        return common_trace(self.by_id(trace_id))

    def inspect(self, row: dict | None, *, trace_id: str | None, complaint: str) -> Inspection:
        if row is not None and trace_id is None:
            trace = from_record(row)
        elif row is None and trace_id:
            trace = self.by_id(trace_id)
        else:
            raise ValueError("Укажите запись Junkie либо ID и каталог локальных архивов")
        args = (trace, self.code, self.corpus, self.cache_dirs, self.year_policy, complaint, self.live, self.scorer,
                self.domain, self.include_excerpt)
        if current_thread() is main_thread():
            return inspection(*args)
        # Service.query использует SIGALRM. В потоке HTTP его установить нельзя.
        return self.worker.submit(inspection, *args).result()
