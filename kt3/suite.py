"""Наборы прогона и выбор версии агента для повтора по записям.

Модуль отдельно от common.py: тот входит в отпечаток кода агента.
"""
from pathlib import Path

from .common import AGENT_EVAL, ROOT, load_agent_inputs


def case_file(summary):
    """В сводках до holdout путь не записан, это dev."""
    path = Path(summary.get("service_eval_file", "kt2/service_eval/dev.jsonl"))
    return path if path.is_absolute() else ROOT / path


def agent_file(summary):
    return ROOT / summary.get("agent_eval_file", AGENT_EVAL / "dev.jsonl")


def portable_path(path):
    """Путь внутри репозитория пишем относительно корня, внешний — полностью."""
    path = Path(path).resolve()
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def agent_request(case, gold):
    """Запрос агента. Для кейсов holdout с эталонным чистым запуском добавляем эталон Junkie.

    Эталон получает только стенд (HoldoutAgent), в трейс и к диагносту он не попадает.
    """
    request = load_agent_inputs(gold)
    if case.get("clean_run") == "junkie_gold":
        expected, steps = gold["expected"], gold["gold_steps"]
        request["reference"] = {
            "action": expected["action"], "relevant_doc_ids": list(expected["relevant_doc_ids"]),
            "filters": steps.get("filters", expected["filters"]), "order_by": steps.get("order_by", expected["order_by"]),
            "search_text_contains": steps.get("search_text_contains"),
            "search": any(call["tool"] == "search_documents" for call in gold["expected_calls"]),
        }
    return request


def make_agent(corpus, suite):
    from .agent import JunkieRef
    from .holdout_agent import HoldoutAgent
    from .dev_agent import DevAgent
    if suite == "holdout":
        return HoldoutAgent(corpus)
    if suite == "dev15":
        return DevAgent(corpus)
    return JunkieRef(corpus)


def make_sandbox(agent, request, case, summary):
    from .adapters.junkie_ref import Sandbox
    from .preflight import injection_ids

    options = {}
    if summary.get("verify_source"):
        options = {"verify_source": True, "engine": summary["diagnosis_engine"]}
    return Sandbox(agent, request, injection_ids(case), variant=case["trace_variant"], **options)


def failure_site(exc):
    """Последний кадр стека внутри репозитория: файл и функция. Текст исключения не берём, в нём бывают данные."""
    import traceback

    from .common import ROOT

    for frame in reversed(traceback.extract_tb(exc.__traceback__)):
        if frame.filename.startswith("<"):  # <stdin>, <string>: не файл проекта
            continue
        path = Path(frame.filename).resolve()
        # <genexpr>, <listcomp>, <lambda> не называют функцию: берём ближайший внешний кадр.
        if ROOT in path.parents and not frame.name.startswith("<"):
            return f"{path.relative_to(ROOT).as_posix()}:{frame.name}"
    return None


def safe_analyze(trace_id, complaint, adapter, **kwargs):
    """Разбор для харнесса. Падение диагноста записываем отказом сервиса и продолжаем прогон.

    Логика диагноста не меняется: так ведёт себя воркер в эксплуатации, а отказ входит в метрики промахом.
    """
    from dataclasses import asdict
    from time import perf_counter
    from uuid import uuid4

    from .diagnosis import analyze
    from .runtime import Limits

    started = perf_counter()
    try:
        return analyze(trace_id, complaint, adapter, **kwargs)
    except Exception as exc:  # граница харнесса: любое исключение диагноста
        types = dict(adapter.description.failure_types)
        problem = {"tool": "analysis", "error": "service_error", "exception": type(exc).__name__,
                   "where": failure_site(exc)}
        return {
            "replay_plan": None, "replay_actual": {"attempts": 0, "usd": 0, "seconds": 0.0},
            "analysis_id": kwargs.get("analysis_id") or uuid4().hex, "trace_id": trace_id,
            "mode": kwargs.get("mode", "service"), "status": "unresolved", "failure_type": None,
            "root_step": None, "secondary": [], "failure_types": types,
            "step_verdicts": {step: "unverified" for step in types}, "findings": [], "evidence": [],
            "citations": [], "missing": [],
            "problems": [problem],
            "reference": None, "replay": [], "replay_runs": [], "termination": "service_error",
            "duration_ms": (perf_counter() - started) * 1000, "cost_usd": 0.0, "events": [],
            "replay_count": 0, "limits": asdict(kwargs.get("limits") or Limits()),
        }
