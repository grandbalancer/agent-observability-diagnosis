"""Разбор одних и тех же жалоб с записью модели и без неё."""

import argparse
from datetime import date, timedelta
from pathlib import Path

from benchmarks.harness.common import ROOT, json_bytes, jsonl, sha256
from benchmarks.harness.evidence import resolve
from . import rank, summary, tool_replay, turion
from .diagnose import references
from .engine import Engine
from .investigate import investigate
from .plan import cached, get_plan
from .traces import load


def tool_report(trace, engine, year_policy, complaint=""):
    check = engine.run(trace, year_policy)
    # Если запись модели отсутствует, изменение выдачи не указывает виновный шаг.
    return dict(trace_id=trace["trace_id"], complaint=complaint, year_policy=year_policy,
                status="unresolved", root_step=None, search=check, references=references(trace, []))


def date_test(engine, report):
    """Проверить границу на одной дате, даже если в архиве в тот день нет файлов."""
    for item in report["findings"]:
        evidence = item["evidence"]
        if evidence.get("field") != "uploaded_at":
            continue
        actual = evidence.get("actual") or {}
        expected = evidence["expected"]
        for bound in sorted(set(actual.values()) | set(expected.values())):
            day = date.fromisoformat(bound)
            for offset in (0, -1):
                record = {"uploaded_at": (day + timedelta(days=offset)).isoformat()}
                before = engine.matches(record, {"uploaded_at": actual})
                after = engine.matches(record, {"uploaded_at": expected})
                if before != after:
                    return dict(record, original=before, proposed=after)


def proposal(report):
    """Первое проверенное изменение по основному выводу. Выбор ID за модель не засчитываем."""
    if not report.get("root_step"):
        return
    for trial in report["trials"]:
        if "recommendation" in report and trial["kind"] != report["recommendation"]:
            continue
        if (trial["kind"] != "selection" and trial["effect"] in {"changed", "returned"}
                and trial.get("after") and trial.get("scope") != "candidates"):
            return trial


def sample(archives):
    traces = {t["trace_id"]: t for ver in ("01", "02") for t in load(archives, ver)}
    source = ROOT / "benchmarks/analysis/junkie"
    baseline = {r["trace_id"]: r["root_step"] for r in jsonl(source / "predictions.jsonl")}
    for saved in jsonl(source / "traces.jsonl"):
        trace = traces[saved["trace_id"]]
        if any(saved[k] != trace[k] for k in ("session", "final")) or (
                saved["metadata"]["run_git_commit"] != trace["metadata"]["run_git_commit"]):
            raise ValueError(f"Другая запись запуска {trace['trace_id']}")
        yield trace, baseline[trace["trace_id"]]


def run(archives, code, corpus, out, year_policy, review=False):
    out.mkdir(parents=True, exist_ok=True)
    engine = Engine(code, corpus)
    search = tool_replay.ToolReplay(code / "full-01", corpus)
    plans, scores, judge = cached(), rank.recorded(), turion.recorded()
    rows = []
    for trace, baseline in sample(archives):
        if trace["metadata"]["run_git_commit"] == tool_replay.COMMIT:
            report = tool_report(trace, search, year_policy)
            text = summary.search_markdown(trace, report)
        else:
            report = investigate(trace, engine, get_plan(trace, plans), scores, judge=judge,
                                 year_policy=year_policy, check_passages=True, review_changes=review)
            if not report["before"] or report["missing"]:
                raise ValueError(f"Не удалось повторить {trace['trace_id']}")
            report["date_test"] = date_test(engine, report)
            text = summary.markdown(trace, report)
        for path, digest in report["references"].items():
            if sha256(json_bytes(resolve(trace, path))) != digest:
                raise ValueError(f"Изменился фрагмент {path}")
        name = trace["trace_id"].split("/")[-1]
        (out / f"{name}.md").write_text(text, encoding="utf-8")
        rows.append(dict(baseline=baseline, report=report))
    (out / "predictions.jsonl").write_bytes(b"".join(json_bytes(r) + b"\n" for r in rows))
    print("Разобрано жалоб", len(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("archives", "code", "corpus", "out"):
        parser.add_argument("--" + arg, type=Path, required=True)
    parser.add_argument("--year-policy", choices=("current", "unknown"), default="unknown")
    parser.add_argument("--review", action="store_true", help="Проверить итоговую рекомендацию")
    run(**vars(parser.parse_args()))
