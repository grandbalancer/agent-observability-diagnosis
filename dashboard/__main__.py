"""Собрать дашборд из Langfuse или журналов разбора."""
import argparse
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from dotenv import dotenv_values

from kt3.common import ROOT
from kt4.dashboard import EXAMPLES, check_all, forecast, indicators, read_traces, validate
from kt4.restore_path import records
from kt4.upload import uid


HERE = Path(__file__).parent
# Прогон: (подпись, каталог результатов, журнал в kt4/logs). Имя трейсов — «kt4-» + имя журнала.
SUITES = {
    "dev": {
        "runs": {
            "sol": ("GPT 6.2 Sol", ROOT / "kt3/results/kt4-sol", "sol"),
            "rules": ("Без модели", ROOT / "kt3/results/kt4-rules", "rules"),
            "replay": ("Реплей", ROOT / "kt4/replay-check", "replay"),
        },
        "examples": EXAMPLES,
        "out": HERE / "index.html",
    },
    "holdout": {
        "runs": {
            "sol": ("GPT 6.2 Sol", ROOT / "kt3/results/kt4-holdout-sol", "holdout-sol"),
            "rules": ("Без модели", ROOT / "kt3/results/kt4-holdout-rules", "holdout-rules"),
            "fixed": ("Sol после правок", ROOT / "kt3/results/kt4-holdout-sol-fixed", "holdout-sol-fixed"),
        },
        "examples": ("H01", "H14", "H18", "H20", "H24"),
        "out": HERE / "holdout.html",
    },
    "dev15": {
        "runs": {
            "fixed": ("Sol после правок", ROOT / "kt3/results/kt4-dev15-sol-after", "dev15-sol-after"),
            "sol": ("Sol до правок", ROOT / "kt3/results/kt4-dev15-sol-before", "dev15-sol-before"),
        },
        "examples": ("S55", "S58", "S61", "S64", "S74"),
        "out": HERE / "dev15.html",
    },
}
FIELDS = ("case_id", "repeat", "analysis_id", "trace_id", "status", "duration_ms", "intake_ms",
          "cost_usd", "steps", "tool_errors", "replay_count", "termination", "model_calls")


def from_log(record):
    timestamp = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
    return dict(record["metadata"], diagnosis=record["output"], start_ms=int(timestamp.timestamp() * 1000))


def blind_check(record, expected):
    spans = record["spans"]
    gold = [expected["root_step"], expected["failure_type"]]
    rules = next((s["output"] for s in spans if s["name"] == "rules"), None)
    if rules is None and record["metadata"]["termination"] == "service_error":
        return {"prediction": None, "evidence": "Разбор прервался ошибкой диагноста",
                "gold": gold}
    if rules is None:
        raise ValueError(f"{record['metadata']['case_id']}. В трейсе нет выхода шага rules")
    step, kind, status, evidence = forecast(spans, record["metadata"]["rule"])
    return {"prediction": [step, kind, status], "evidence": evidence, "gold": gold}


def detail(row, record, expected, examples):
    if row["diagnosis"] != record["output"] or row["trace_id"] != record["trace_id"]:
        raise ValueError(f"Журнал расходится с трейсом {row['analysis_id']}")
    result = {key: row[key] for key in FIELDS}
    for field in ("duration_ms", "intake_ms", "cost_usd"):
        result[field] = round(row[field], 8)
    result["step"] = row["diagnosis"]["root_step"]
    result["kind"] = row["diagnosis"]["failure_type"]
    result["agent"] = uid(row["analysis_id"], row["trace_id"])
    result["spans"] = [
        [s["name"], round(s["start_ms"], 4), round(s["duration_ms"], 4), s.get("error")]
        for s in record["spans"]
    ]
    if row["mode"] == "service" and row["case_id"] in examples and row["repeat"] == 1:
        result["check"] = blind_check(record, expected)
    return result


def dataset(results: Path, log: str, examples, client: httpx.Client | None):
    name = "kt4-" + log
    path = ROOT / "kt4/logs" / f"{log}.jsonl.gz"
    logs = {r["analysis_id"]: r for r in records(path) if r["name"] == name}
    rows = read_traces(client, name) if client else [from_log(r) for r in logs.values()]
    if {r["analysis_id"] for r in rows} != logs.keys():
        raise ValueError(f"Набор трейсов {name} расходится с журналом")
    summary = json.loads((results / "summary.json").read_text(encoding="utf-8"))
    groups, expected = validate(rows, summary)
    gold = {case: [g["root_step"], g["failure_type"]] for case, g in expected.items()
            if g["score_type_step"] and g["failure_type"] != "none"}

    def observations(row):
        record = logs[row["analysis_id"]]
        return record["spans"], record["output"]

    result = {"gold": gold, "all_checks": check_all(rows, observations)}
    for mode in sorted(groups):
        group = groups[mode]
        group.sort(key=lambda r: (r["case_id"], r["repeat"]))
        dev = summary["dev"][mode]
        scores = [r["M1"] for r in [*dev["repeats"], dev["consensus"]]]
        result[mode] = {
            "runs": [detail(r, logs[r["analysis_id"]], expected[r["case_id"]], examples) for r in group],
            "metrics": indicators(group),
            "quality": [[m["sum"], m["n"]] for m in scores],
        }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-logs", action="store_true", help="Собрать без подключения к Langfuse")
    parser.add_argument("--suite", choices=sorted(SUITES), default="dev", help="Набор кейсов")
    parser.add_argument("--out", type=Path, help="Путь к HTML, по умолчанию в dashboard")
    args = parser.parse_args()
    suite = SUITES[args.suite]
    out = args.out or suite["out"]

    def build(client):
        # У повтора те же analysis_id, что у исходного запуска, даже после изменения кода.
        return {run: dataset(results, log, suite["examples"], None if run == "replay" else client)
                for run, (_, results, log) in suite["runs"].items()}

    env = dotenv_values(ROOT / ".env")
    host = env.get("LANGFUSE_HOST", "http://127.0.0.1:3000")
    url = urlsplit(host)
    if url.hostname not in {"127.0.0.1", "localhost", "::1"} or url.scheme not in {"http", "https"}:
        parser.error("Для дашборда нужен локальный адрес Langfuse")
    if url.username is not None or url.query or url.fragment:
        parser.error("Укажите адрес Langfuse без авторизации и параметров")
    host = host.rstrip("/")
    if args.from_logs:
        data = build(None)
    else:
        if not env.get("LANGFUSE_PUBLIC_KEY") or not env.get("LANGFUSE_SECRET_KEY"):
            parser.error("Настройте Langfuse в .env или укажите --from-logs")
        auth = (env["LANGFUSE_PUBLIC_KEY"], env["LANGFUSE_SECRET_KEY"])
        with httpx.Client(base_url=host, auth=auth, timeout=30, trust_env=False) as client:
            data = build(client)

    data["source"] = "Журналы" if args.from_logs else "Langfuse"
    data["suite"] = args.suite
    data["runs"] = [[run, label] for run, (label, _, _) in suite["runs"].items()]
    data["project"] = f"{host}/project/" + env.get("LANGFUSE_PROJECT_ID", "kt4-diagnosis")
    data["agent"] = f"{host}/project/" + env.get("LANGFUSE_AGENT_PROJECT_ID", "kt4-agent")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    for file in ("style.css", "app.js"):
        page = page.replace("{{" + file + "}}", (HERE / file).read_text(encoding="utf-8"))
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    out.write_text(page.replace("{{data}}", payload.replace("<", "\\u003c")), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
