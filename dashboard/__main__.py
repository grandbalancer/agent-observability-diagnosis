"""Собрать дашборд из Langfuse или журналов разбора."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from dotenv import dotenv_values

from benchmarks.harness.common import HARNESS, ROOT, jsonl
from benchmarks.harness.suite import case_file, run_id
from benchmarks.analysis.dashboard import EXAMPLES, check_all, forecast, indicators, read_log, read_traces, validate
from benchmarks.analysis.slices import pair_results
from benchmarks.analysis.upload import uid


HERE = Path(__file__).parent
HOLDOUT = ("H01", "H14", "H18", "H20", "H24")
DEV15 = ("S55", "S58", "S61", "S64", "S74")
DEFENSE = ("V04", "V11", "V16", "V23", "V27", "V37")

# Ключи прогонов остаются в ссылках. В скобках подпись, имя журнала и примеры для проверки по шагам.
SUITES = {
    "dev": {
        "sol": ("GPT 6.2 Sol", "sol", EXAMPLES),
        "rules": ("Без модели", "rules", EXAMPLES),
        "replay": ("Реплей", "replay", EXAMPLES),
        "defense-dev": ("Перед защитой", "defense-dev", ("S01", "S02", "S30", "S36", "S39", "S43")),
    },
    "holdout": {
        "sol": ("GPT 6.2 Sol", "holdout-sol", HOLDOUT),
        "rules": ("Без модели", "holdout-rules", HOLDOUT),
        "fixed": ("Sol после правок", "holdout-sol-fixed", HOLDOUT),
        "defense-old": ("Перед защитой", "defense-old", ("H02", "H11", "H14", "H17", "H24", "H26")),
    },
    "dev15": {
        "fixed": ("Sol после правок", "dev15-sol-after", DEV15),
        "sol": ("Sol до правок", "dev15-sol-before", DEV15),
        "defense-dev15": ("Перед защитой", "defense-dev15", ("S55", "S58", "S61", "S68", "S71", "S73")),
    },
    "defense": {
        "defense-new384": ("Лимит", "defense-new384", DEFENSE),
        "defense-new1024": ("Лимит", "defense-new1024", DEFENSE),
        "defense-revision": ("После правок", "defense-revision", DEFENSE),
    },
    "pairs": {
        "defense-pairs": ("До правок", "defense-pairs", ("Q14", "Q43", "Q28", "Q39", "Q48", "Q11")),
        "defense-catalog": ("После правок", "defense-catalog", ("Q14", "Q43", "Q28", "Q39", "Q48", "Q11")),
    },
}
FIELDS = ("case_id", "repeat", "analysis_id", "trace_id", "status", "duration_ms", "intake_ms",
          "cost_usd", "steps", "tool_errors", "replay_count", "termination", "model_calls")


def blind_check(record: dict, expected: dict) -> dict:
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


def detail(row: dict, record: dict, expected: dict, examples: tuple[str, ...]) -> dict:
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


def dataset(summary: dict, path: Path, name: str, examples: tuple[str, ...], client: httpx.Client | None) -> dict:
    rows, logs = read_log(path, name)
    if client:
        rows = read_traces(client, name)
        if {r["analysis_id"] for r in rows} != logs.keys():
            raise ValueError(f"Набор трейсов {name} расходится с журналом")
    groups, expected = validate(rows, summary)
    gold = {case: [g["root_step"], g["failure_type"]] for case, g in expected.items()
            if g["score_type_step"] and g["failure_type"] != "none"}

    def observations(row: dict):
        record = logs[row["analysis_id"]]
        return record["spans"], record["output"]

    result = {"gold": gold, "all_checks": check_all(rows, observations), "model": bool(summary["diagnosis_model"])}
    for mode in sorted(groups):
        group = groups[mode]
        group.sort(key=lambda r: (r["case_id"], r["repeat"]))
        dev = summary["dev"][mode]
        scores = [r["M1"] for r in [*dev["repeats"], dev["consensus"]]]
        result[mode] = {
            "runs": [detail(r, logs[r["analysis_id"]], expected[r["case_id"]], examples) for r in group],
            "metrics": indicators(group),
            "quality": [[m["sum"], m["n"]] for m in scores],
            "checks": {key: [dev["consensus"][key]["sum"], dev["consensus"][key]["n"]]
                       for key in ("M3", "M4", "M6")},
        }
    return result


def build(suite: str, client: httpx.Client | None = None) -> dict:
    data = {"runs": []}
    for run, (label, log, examples) in SUITES[suite].items():
        name = run_id(log)
        path = ROOT / "benchmarks/analysis/logs" / f"{log}.jsonl.gz"
        results = ROOT / "benchmarks/analysis/replay-check" if run == "replay" else HARNESS / "results" / log
        summary_path = results / "summary.json"
        if log.startswith("defense-") and not (path.is_file() and summary_path.is_file()):
            continue
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        if label == "Лимит":
            label += f' {summary["model_parameters"]["max_tokens"]} токена'
        # У реплея те же analysis_id, что и у исходного запуска.
        data[run] = dataset(summary, path, name, examples, None if run == "replay" else client)
        if suite == "pairs":
            data[run]["pairs"] = pair_results(jsonl(case_file(summary)), jsonl(results / "predictions.jsonl"), summary)
        data["runs"].append([run, label])
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-logs", action="store_true", help="Собрать без подключения к Langfuse")
    parser.add_argument("--suite", choices=sorted(SUITES), default="dev", help="Набор кейсов")
    parser.add_argument("--out", type=Path, help="Путь к HTML, по умолчанию в dashboard")
    args = parser.parse_args()
    out = args.out or HERE / ("index.html" if args.suite == "dev" else f"{args.suite}.html")

    env = dotenv_values(ROOT / ".env")
    host = env.get("LANGFUSE_HOST", "http://127.0.0.1:3000")
    url = urlsplit(host)
    if url.hostname not in {"127.0.0.1", "localhost", "::1"} or url.scheme not in {"http", "https"}:
        parser.error("Для дашборда нужен локальный адрес Langfuse")
    if url.username is not None or url.query or url.fragment:
        parser.error("Укажите адрес Langfuse без авторизации и параметров")
    host = host.rstrip("/")
    if args.from_logs:
        data = build(args.suite)
    else:
        if not env.get("LANGFUSE_PUBLIC_KEY") or not env.get("LANGFUSE_SECRET_KEY"):
            parser.error("Настройте Langfuse в .env или укажите --from-logs")
        auth = (env["LANGFUSE_PUBLIC_KEY"], env["LANGFUSE_SECRET_KEY"])
        with httpx.Client(base_url=host, auth=auth, timeout=30, trust_env=False) as client:
            data = build(args.suite, client)

    if not data["runs"]:
        parser.error("Для нового набора нужны журнал в benchmarks/analysis/logs и сводка прогона в benchmarks/harness/results")
    data["source"] = "Журналы" if args.from_logs else "Langfuse"
    data["suite"] = args.suite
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
