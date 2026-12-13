"""Отдельно оцениваем исход задачи, шаг из разметки и расхождение с графом."""

import argparse
import csv
import json
from collections import Counter
from collections.abc import Iterator
from hashlib import sha256
from pathlib import Path

from replay import COMMIT, environment, source, visible


def detection(success, signal):
    if signal:
        return "FP" if success else "TP"
    return "TN" if success else "FN"


def check_predictions(traces: list[tuple[dict, dict]], predictions: list[dict]) -> dict[str, dict]:
    ids = {trace["trace_id"] for _, trace in traces}
    by_id = {p["trace_id"]: p for p in predictions}
    if len(traces) != 90 or len(ids) != 90 or len(predictions) != 90 or set(by_id) != ids:
        raise ValueError("Нужен один прогноз для каждого из 90 открытых трейсов")
    for trace_id, prediction in by_id.items():
        step = prediction["root_step"]
        if prediction["status"] not in ("probable", "unresolved"):
            raise ValueError(f"Неверный статус в {trace_id}")
        if step is not None and (type(step) is not int or step < 1):
            raise ValueError(f"Неверный номер шага в {trace_id}")
    return by_id


def score(repo: Path, predictions: list[dict]) -> Iterator[dict]:
    traces = list(visible(repo))
    by_id = check_predictions(traces, predictions)
    shop = environment(repo)
    labels = csv.DictReader(source(repo, "labels_adjudicated.csv").decode().splitlines())
    steps = {r["trace_id"]: r["first_error_step"] for r in labels if r["trace_id"] in by_id}
    for task, trace in traces:
        trace_id = trace["trace_id"]
        prediction = by_id[trace_id]
        step = prediction["root_step"]
        status = prediction["status"]
        signal = status == "probable" and step is not None
        success = shop.task_success(task, trace["steps"])
        _, log = shop.replay(task, trace["steps"])
        last_error = next((e["i"] for e in reversed(log) if e["error"]), None)
        divergence = shop.divergence(task, log)
        yield {
            "trace_id": trace_id, "version": trace["agent_version"], "task_success": success,
            "status": status, "root_step": step, "failure_type": prediction["failure_type"],
            "detection": detection(success, signal),
            "tool_error_baseline": detection(success, last_error is not None),
            "last_tool_error": last_error, "last_step": log[-1]["i"] if log else None,
            "adjudicated": trace_id in steps,
            "adjudicated_step": int(steps[trace_id]) if steps.get(trace_id) else None,
            "divergence_step": divergence[0] if divergence else None,
        }


def metrics(rows, field):
    counts = Counter(r[field] for r in rows)
    predicted = counts["TP"] + counts["FP"]
    failed = counts["TP"] + counts["FN"]
    return {
        **{key: counts[key] for key in ("TP", "FP", "TN", "FN")},
        "precision": counts["TP"] / predicted if predicted else None,
        "recall": counts["TP"] / failed if failed else None,
    }


def agreement(rows, field):
    labeled = [r for r in rows if r[field] is not None]
    return {
        "n": len(labeled),
        "matches": sum(r["status"] == "probable" and r["root_step"] == r[field] for r in labeled),
        "last_tool_error_matches": sum(r["last_tool_error"] == r[field] for r in labeled),
        "last_step_matches": sum(r["last_step"] == r[field] for r in labeled),
    }


def summary(rows):
    return {
        "n": len(rows),
        "detection": metrics(rows, "detection"),
        "tool_error_baseline": metrics(rows, "tool_error_baseline"),
        "adjudicated": sum(r["adjudicated"] for r in rows),
        "adjudicated_step": agreement(rows, "adjudicated_step"),
        "divergence_step": agreement(rows, "divergence_step"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--predictions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--sha256", help="Хеш прогнозов до открытия разметки")
    args = parser.parse_args()
    path = args.out / "summary.json"
    data = args.predictions.read_bytes()
    digest = sha256(data).hexdigest()
    expected = args.sha256
    if path.exists() and not expected:
        expected = json.loads(path.read_text(encoding="utf-8"))["predictions_sha256"]
    if expected and expected != digest:
        parser.error("Не совпал SHA-256 прогнозов")

    predictions = [json.loads(line) for line in data.splitlines() if line.strip()]
    rows = list(score(args.repo, predictions))
    stats = {"commit": COMMIT, "predictions_sha256": digest, **summary(rows)}
    stats["versions"] = {
        version: summary([r for r in rows if r["version"] == version])
        for version in sorted({r["version"] for r in rows})
    }
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "cases.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with path.open("w", encoding="utf-8") as stream:
        json.dump(stats, stream, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
