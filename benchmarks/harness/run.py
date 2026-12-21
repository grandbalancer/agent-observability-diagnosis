"""Общий вход для B0, системы и многошаговых сценариев КТ-3."""
import argparse
import json
import os
import platform
from concurrent.futures import ThreadPoolExecutor
from copy import copy
from dataclasses import asdict
from datetime import datetime, timezone
from itertools import count as counter
from pathlib import Path
from time import perf_counter, sleep
from urllib.parse import urlsplit

from .adapters.junkie_path import with_document_path
from .adapters.junkie_reference import CURRENT_ENGINE, run_prompts
from .adapters.junkie_schema import AGENT_MODEL, SCHEMA
from .common import (
    AGENT_EVAL,
    JUNKIE_COMMIT,
    SEED,
    SERVICE_EVAL,
    jsonl,
    sha256,
    write_json,
)
from .corpus import Corpus
from .evidence import evidence_artifact
from .evidence_eval import check as check_evidence
from diagnose.engine import diagnosis
from .model import HypothesisModel, RecordedModel
from .preflight import check_agent, gold_check
from .repeat_metrics import case_table, comparison, dev_report
from .replay import recorded_model, scenario_reports
from .runtime import Limits, Runtime, ToolError
from .scenarios import scenarios
from .score import consensus, render, score
from .suite import agent_file, agent_request, make_agent, make_sandbox, portable_path, source_version
from .telemetry import rate_limit, record_analysis, rejected_by_api


def count_model_calls(summary, reports):
    for report in reports:
        for event in report["events"]:
            if event["name"] not in Runtime.MODEL_TOOLS:
                continue
            stats = summary["model_usage"].setdefault(event["name"], {
                "calls": 0, "outcomes": {}, "finish_reasons": {}, "input_tokens": 0, "output_tokens": 0,
                "reasoning_tokens": 0, "responses_with_reasoning_usage": 0,
            })
            stats["calls"] += 1
            outcome = event["error"] or event["status"]
            stats["outcomes"][outcome] = stats["outcomes"].get(outcome, 0) + 1
            finish = event.get("finish_reason")
            if finish is not None:
                stats["finish_reasons"][finish] = stats["finish_reasons"].get(finish, 0) + 1
            stats["input_tokens"] += event["input_tokens"]
            stats["output_tokens"] += event["output_tokens"]
            if event.get("reasoning_tokens") is not None:
                stats["reasoning_tokens"] += event["reasoning_tokens"]
                stats["responses_with_reasoning_usage"] += 1


def resume_rejected(reports, diagnose, summary, case_id, mode):
    # Пауза нужна после любого 429. Повторяем только разборы без единого ответа модели.
    waited = 0
    recent = reports
    while delay := max(map(rate_limit, recent), default=0):
        waited += delay
        if waited > Limits().seconds:
            raise SystemExit("Шлюз недоступен дольше бюджета разбора")
        summary.setdefault("api_pauses", []).append({
            "id": case_id, "mode": mode, "seconds": delay,
            "rejected": [r["analysis_id"] for r in recent if rejected_by_api(r)],
            "partial": [r["analysis_id"] for r in recent if rate_limit(r) and not rejected_by_api(r)],
        })
        sleep(delay)
        recent = []
        for i, report in enumerate(reports):
            if rejected_by_api(report):
                reports[i] = diagnose(i)
                recent.append(reports[i])
                if rate_limit(reports[i]):
                    break


def run_dev(args, cases, gold, agent, modes, model, summary):
    log = args.out / "events.jsonl" if args.telemetry else None
    ids = {}
    if args.recorded_from:
        ids = {(r["id"], r["mode"], r["repeat"]): r["analysis_id"]
               for r in jsonl(args.recorded_from / "predictions.jsonl")}
    rules = {row["id"]: row["checks"] for row in jsonl(args.evidence_checks)}
    preflight = [gold_check(case, gold[case["agent_case"]["junkie_id"]], agent) for case in cases]
    write_json(args.out / "preflight.json", preflight)
    qualified = {item["id"]: item for item in preflight if item["admitted"]}
    summary["preflight"] = {
        "total": len(preflight), "admitted": len(qualified), "excluded": [p for p in preflight if not p["admitted"]],
    }
    by_mode = {mode: [] for mode in modes}
    artifact_hashes = {}
    with (args.out / "predictions.jsonl").open("w", encoding="utf-8") as stream:
        for case in cases:
            case_id = case["id"]
            if case_id not in qualified:
                continue
            agent_row = gold[case["agent_case"]["junkie_id"]]
            request = agent_request(case, agent_row)
            adapter = make_sandbox(agent, request, case, summary)
            trace = adapter.trace
            source = safe_read(adapter.read_source)
            index = safe_read(adapter.read_index, trace["metadata"]["index_version"])
            code_available = adapter.check_version(trace["metadata"].get("git_sha"))
            artifact = evidence_artifact(trace, source, index, code_available=code_available,
                                         schema=SCHEMA, complaint=case["complaint"])
            artifact_path = args.out / "traces" / f"{case_id}.json"
            write_json(artifact_path, artifact)
            recorded = artifact_path.read_bytes()
            artifact_hashes[case_id] = sha256(recorded)
            artifact = json.loads(recorded)
            pre = qualified[case_id]
            facts = [{"check": rule, "passed": check_evidence(artifact, *rule)} for rule in rules[case_id]]
            write_json(args.out / "evidence-checks" / f"{case_id}.json", facts)

            def judge(candidate):
                return not check_agent(candidate, agent_row, agent.fixtures[request["fixture_id"]])

            for mode in modes:
                def diagnose(i):
                    analysis_id = ids[case_id, mode, i + 1] if args.recorded_from else None
                    return record_analysis(log, args.telemetry, summary, case_id, i + 1,
                                   trace["trace_id"], case["complaint"], copy(adapter), mode=mode, analysis_id=analysis_id,
                                   wait_for_api=args.wait_for_api,
                                   model=model if mode != "baseline" else None,
                                   reference_matches=judge if mode == "known" else None)

                if model and mode != "baseline" and args.workers > 1:
                    with ThreadPoolExecutor(args.workers) as pool:
                        reports = list(pool.map(diagnose, range(args.repeats)))
                else:
                    reports = [diagnose(i) for i in range(args.repeats)]
                if args.wait_for_api:
                    resume_rejected(reports, diagnose, summary, case_id, mode)
                count_model_calls(summary, reports)
                if summary["document_path"]:
                    reports = [with_document_path(report, artifact) for report in reports]
                for i, report in enumerate(reports, 1):
                    stream.write(json.dumps({"id": case_id, "repeat": i, **report}, ensure_ascii=False) + "\n")
                report_file = args.out / "reports" / mode / case_id / "report.md"
                report_file.parent.mkdir(parents=True, exist_ok=True)
                voted = consensus(reports)
                text = render(voted, f"../../../traces/{case_id}.json")
                text += case_table(reports, voted)
                text += "\n[Журнал повторов](../../../predictions.jsonl)\n"
                report_file.write_text(text, encoding="utf-8")
                by_mode[mode].append((case, reports, artifact, pre, [fact["passed"] for fact in facts]))
    write_json(args.out / "trace-hashes.json", artifact_hashes)
    summary["trace_manifest_sha256"] = sha256((args.out / "trace-hashes.json").read_bytes())
    summary["dev"] = {}
    for mode, items in by_mode.items():
        metrics = score(items, args.repeats)
        repeats = []
        for i in range(args.repeats):
            result = score([(case, [reports[i]], artifact, pre, facts)
                            for case, reports, artifact, pre, facts in items], 1)
            repeats.append({key: value for key, value in result.items() if not key.startswith("symptom_")})
        summary["dev"][mode] = {"consensus": metrics, "repeats": repeats,
                                **comparison(repeats, metrics, [row[1] for row in items])}
    (args.out / "dev-report.md").write_text(dev_report(summary["dev"]), encoding="utf-8", newline="\n")
    return bool(qualified)


def safe_read(tool, *args):
    try:
        return tool(*args)
    except ToolError:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--junkie", type=Path, required=True,
                        help="ZIP указанного коммита или путь к корню распакованного Junkie")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cache", type=Path, help="Необязательный локальный кэш текста")
    parser.add_argument("--suite", choices=("all", "dev", "dev15", "scenarios", "holdout"), default="all",
                        help="all (dev и сценарии), dev15 (дополнительный срез), holdout (из --cases-file)")
    parser.add_argument("--cases-file", type=Path, help="Набор кейсов, по умолчанию dev.jsonl")
    parser.add_argument("--agent-cases", type=Path, help="Запросы агента для holdout, по умолчанию benchmarks/datasets/agent_eval/dev.jsonl")
    parser.add_argument("--verify-source", action="store_true", help="Сверять выдачу с исходными документами")
    parser.add_argument("--wait-for-api", action="store_true", help="При HTTP 429 дождаться доступности API")
    parser.add_argument("--evidence-checks", type=Path,
                        help="Условия проверки доказательств, по умолчанию evidence_checks.jsonl для dev")
    parser.add_argument("--mode", choices=("both", "ablation", "baseline", "service", "hypotheses", "known"), default="both")
    parser.add_argument("--repeats", type=int, choices=(1, 3), default=3)
    parser.add_argument("--case", action="append", help="Запустить указанный ID dev. Можно повторять")
    parser.add_argument("--recorded-from", type=Path, help="Папка исходного запуска с моделью")
    parser.add_argument("--telemetry", help="Имя прогона в Langfuse. Создаёт events.jsonl для загрузки")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=1,
                        help="Сколько независимых повторов одного кейса выполнять одновременно")
    parser.add_argument("--model-config", type=Path,
                        help="Явно включить внешнюю модель: выбор гипотез и предложение эталона итога")
    args = parser.parse_args()
    if args.verify_source and args.suite in {"all", "scenarios"}:
        parser.error("Для --verify-source укажите --suite dev, dev15 или holdout")
    if args.wait_for_api and (not args.model_config or not args.telemetry or args.suite in {"all", "scenarios"}):
        parser.error("--wait-for-api требует --model-config, --telemetry и отдельный набор кейсов")
    if args.case and args.suite == "scenarios":
        parser.error("--case применяется к dev")
    if not args.junkie.exists():
        parser.error("--junkie не найден")
    if args.out.exists() and (not args.out.is_dir() or any(args.out.iterdir())):
        parser.error("--out должен указывать на пустой или новый каталог")
    if args.model_config and args.mode == "baseline":
        parser.error("--model-config применим к системе")
    if args.suite == "holdout" and not (args.cases_file and args.evidence_checks):
        parser.error("Для holdout укажите --cases-file и --evidence-checks")
    if args.suite != "holdout" and (args.cases_file or args.evidence_checks or args.agent_cases):
        parser.error("--cases-file, --agent-cases и --evidence-checks применяются к holdout")
    if args.recorded_from and args.model_config:
        parser.error("Выберите живой запуск или воспроизведение")
    recording = json.loads((args.recorded_from / "summary.json").read_bytes()) if args.recorded_from else {}
    if args.recorded_from and recording.get("verify_source", False) != args.verify_source:
        parser.error("При повторе нужен тот же режим --verify-source, что и в исходном запуске")
    folder = SERVICE_EVAL / "dev15" if args.suite == "dev15" else SERVICE_EVAL
    service_path = args.cases_file or folder / "dev.jsonl"
    args.evidence_checks = args.evidence_checks or folder / "evidence_checks.jsonl"
    agent_path = args.agent_cases or agent_file(recording)
    agent_hash = sha256(agent_path.read_bytes())
    if args.recorded_from and recording["agent_dev_sha256"] != agent_hash:
        parser.error("Запросы агента отличаются от исходного запуска")
    cases = jsonl(service_path)
    split = "holdout" if args.suite == "holdout" else "dev"
    if any(case["split"] != split for case in cases):
        parser.error(f"В наборе есть кейсы не из {split}")
    checked = {row["id"] for row in jsonl(args.evidence_checks)}
    if checked != {case["id"] for case in cases}:
        parser.error("Условия доказательств должны покрывать ровно кейсы набора")
    if args.case:
        invalid = set(args.case) - {case["id"] for case in cases}
        if invalid:
            parser.error("Неизвестные ID набора: " + ", ".join(sorted(invalid)))
        cases = [case for case in cases if case["id"] in args.case]
    gold = {row["id"]: row for row in jsonl(agent_path)}
    missing = {case["agent_case"]["junkie_id"] for case in cases} - gold.keys()
    if missing:
        parser.error("Нет запросов агента для " + ", ".join(sorted(missing)))
    model = recorded_model(args.recorded_from) if args.recorded_from else None
    if args.model_config:
        config = json.loads(args.model_config.read_text(encoding="utf-8"))
        if config.get("kind") == "recorded":
            parser.error("Для воспроизведения укажите --recorded-from")
        model = HypothesisModel(config, args.out / "responses.jsonl")
    started = perf_counter()
    timestamp = datetime.now(timezone.utc).isoformat()
    corpus = Corpus(args.junkie, args.cache)
    agent = make_agent(corpus, args.suite)
    engine = recording.get("diagnosis_engine", CURRENT_ENGINE if args.verify_source else "local-contract-checks-v5")
    version = {"holdout": "holdout-1.4", "dev15": "1.5"}.get(args.suite, "1.4.1")
    if args.agent_cases:
        version = "pairs-1.0" if service_path.parent.name == "pairs" else "defense-1.0"
    version = recording.get("service_dev_version", version)
    modes = {"both": ("baseline", "service"), "ablation": ("baseline", "hypotheses", "service")}.get(args.mode, (args.mode,))
    code_version = source_version()
    summary = {"schema_version": 8, "workers": args.workers, "started_at": timestamp, "python": platform.python_version(),
               "platform": platform.system(), "pypdf": corpus.pdf_version,
               "code_sha256": code_version, "junkie_commit": JUNKIE_COMMIT, "agent_code_fingerprint": agent.version,
               "corpus_sha256": corpus.digest,
               "service_dev_version": version,
               "service_eval_split": split, "service_eval_file": portable_path(service_path),
               "service_dev_sha256": sha256(service_path.read_bytes()),
               "evidence_checks_sha256": sha256(args.evidence_checks.read_bytes()),
               "evidence_checks_file": portable_path(args.evidence_checks),
               "diagnostic_injection_sha256": sha256((SERVICE_EVAL / "diagnostic_injection.json").read_bytes()),
               "agent_eval_file": portable_path(agent_path), "agent_dev_sha256": agent_hash,
               "verify_source": args.verify_source,
               "tool_contract_sha256": sha256((AGENT_EVAL / "fixtures" / "tool_contract.json").read_bytes()),
               "environment_sha256": sha256((AGENT_EVAL / "fixtures" / "environment.json").read_bytes()),
               "taxonomy_version": "1.0", "taxonomy_sha256": sha256((SERVICE_EVAL / "taxonomy.md").read_bytes()),
               "baseline_version": "B0-v3",
               "baseline_sha256": sha256(Path(diagnosis.__file__).read_bytes()),
               "seed": SEED, "temperature": 0, "agent_model": AGENT_MODEL,
               "python_hash_seed": os.environ.get("PYTHONHASHSEED"),
               "diagnosis_model": model.version if model else None,
               "model_kind": (model.config.get("kind", "api") if model else None),
               "model_responses_sha256": None,
               "model_receives_complaint": bool(model and model.config.get("include_complaint")),
               "model_receives_source_catalog": bool(model and model.config.get("include_source_catalog")),
               "diagnosis_engine": engine,
               "agent_parameters": {"temperature": 0, "seed": SEED},
               "model_parameters": None, "model_usage": {},
               "usd_per_million": {"input": model.input_price, "output": model.output_price} if model else None,
               "prompts": run_prompts(args.verify_source, engine), "limits": asdict(Limits()), "suite": args.suite,
               "modes": list(modes), "repeats": args.repeats, "case_filter": args.case}
    summary["tool_timeouts_seconds"] = Runtime.TIMEOUTS
    summary["document_path"] = recording.get("document_path", not args.recorded_from and args.verify_source)
    summary["tool_call_limits"] = {**Runtime.CALL_LIMITS, "replay": summary["limits"]["replays"]}
    if model and not isinstance(model, RecordedModel):
        summary["model_parameters"] = {**model.parameters, "response_format": "json_schema", "temperature": model.parameters.get("temperature"),
                                       "seed": model.parameters.get("seed")}
        endpoint = urlsplit(model.config["endpoint"])
        summary["model_api"] = {"protocol": "chat.completions", "gateway": model.config.get("gateway"),
                                "endpoint": endpoint._replace(query="", fragment="").geturl(),
                                "max_input_tokens": model.max_input_tokens, "encoding": model.encoding.name,
                                "expected_response_model": model.config.get("response_model", model.version),
                                "omitted_parameters": [k for k in ("temperature", "seed", "top_p",
                                     "frequency_penalty", "presence_penalty", "stop", "response_format")
                                     if k not in summary["model_parameters"] or summary["model_parameters"][k] is None],
                                "cost_basis": "estimate_from_usage_and_configured_rates"}
    if args.recorded_from:
        summary["model_parameters"] = recording["model_parameters"]
        summary["recorded_from"] = args.recorded_from.name
    summary["setup_duration_ms"] = (perf_counter() - started) * 1000
    args.out.mkdir(parents=True, exist_ok=True)
    valid = True
    if args.suite != "scenarios":
        valid = run_dev(args, cases, gold, agent, modes, model, summary)
    if args.suite in {"all", "scenarios"}:
        summary["scenarios"] = {}
        for mode in (("baseline", "service") if args.mode == "ablation" else modes):
            sequence = counter(1)
            original = iter(scenario_reports(args.recorded_from, mode)) if args.recorded_from else None
            log = args.out / "events.jsonl" if args.telemetry else None

            def observe(*inputs, **options):
                if original is not None:
                    options["analysis_id"] = next(original)["analysis_id"]
                return record_analysis(log, f"{args.telemetry}-scenarios", summary, "scenario",
                                       next(sequence), *inputs, **options)

            results = scenarios(agent, gold, mode, model if mode != "baseline" else None, analyze=observe)
            write_json(args.out / f"scenarios-{mode}.json", results)
            count = sum(row["passed"] for row in results)
            reports = [leg["report"] for row in results for leg in row["chain"] if "report" in leg]
            count_model_calls(summary, reports)
            summary["scenarios"][mode] = {
                "passed": count, "n": len(results), "duration_ms": sum(row["duration_ms"] for row in reports),
                "cost_usd": sum(row["cost_usd"] for row in reports),
                "checks": {row["id"]: row["assertions"] for row in results},
            }
            if mode == "service":
                valid = valid and count == len(results)
    summary["run_duration_ms"] = (perf_counter() - started) * 1000
    summary["run_cost_usd"] = sum(item["consensus"]["M10"]["total_cost_usd"] for item in summary.get("dev", {}).values())
    summary["run_cost_usd"] += sum(item["cost_usd"] for item in summary.get("scenarios", {}).values())
    if model and model.responses_path.exists():
        summary["model_responses_sha256"] = sha256(model.responses_path.read_bytes())
    write_json(args.out / "summary.json", summary)
    print(f"Отчёт: {args.out / 'summary.json'}")
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
