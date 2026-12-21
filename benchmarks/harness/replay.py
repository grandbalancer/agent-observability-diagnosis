"""Повтор конкретного разбора на записанных ответах без подключения к модели."""
import argparse
import json
import os
from pathlib import Path

from .adapters.junkie_path import with_document_path
from .adapters.junkie_reference import run_prompts
from .common import JUNKIE_COMMIT, HARNESS, jsonl, sha256
from .corpus import Corpus
from .diagnosis import analyze
from .model import RecordedModel
from .runtime import Limits
from .scenarios import scenarios
from .score import render
from .suite import agent_file, agent_request, case_file, make_agent, make_sandbox


def scenario_reports(folder, mode):
    rows = json.loads((folder / f"scenarios-{mode}.json").read_bytes())
    return [leg["report"] for row in rows for leg in row["chain"] if "report" in leg]


def recorded_model(folder):
    summary = json.loads((folder / "summary.json").read_bytes())
    if not summary["diagnosis_model"]:
        return None
    for name, prompt in run_prompts(summary.get("verify_source"), summary.get("diagnosis_engine")).items():
        if summary["prompts"][name]["sha256"] != prompt["sha256"]:
            raise ValueError(f"Изменился промпт {name}")
    name = summary.get("recorded_from", folder.name)
    model_dir = HARNESS / "model_runs" / Path(name).name.removeprefix("kt4-")
    responses = folder / "responses.jsonl"
    if not responses.exists():
        responses = model_dir / "responses.jsonl"
    if sha256(responses.read_bytes()) != summary["model_responses_sha256"]:
        raise ValueError(f"Изменён журнал {responses}")
    config = model_dir / "config.json"
    if not config.exists():
        config = HARNESS / "model_runs" / summary["diagnosis_model"] / "config.json"
    return RecordedModel(dict(json.loads(config.read_bytes()), responses=str(responses.resolve())))


def differences(old, new):
    keys = ("mode", "root_step", "failure_type", "status", "secondary", "step_verdicts",
            "evidence", "citations", "findings", "missing", "reference", "problems", "termination",
            "replay", "replay_plan", "replay_count", "limits", "cost_usd")
    changed = [key for key in keys if old[key] != new[key]]
    for key in ("document_path", "document_files"):
        if old.get(key) != new.get(key):
            changed.append(key)
    for name, skip in (("replay_runs", "trace_id"), ("events", "duration_ms")):
        def stable(report):
            return [{k: v for k, v in event.items() if k != skip} for event in report[name]]

        if stable(old) != stable(new):
            changed.append(name)
    return changed


def replay_dev(folder, original, agent, gold, model):
    case_id = original["id"]
    summary = json.loads((folder / "summary.json").read_bytes())
    cases = case_file(summary)
    if sha256(cases.read_bytes()) != summary["service_dev_sha256"]:
        raise ValueError(f"Набор кейсов {cases} отличается от сводки")
    case = next(c for c in jsonl(cases) if c["id"] == case_id)
    request = agent_request(case, gold[case["agent_case"]["junkie_id"]])
    adapter = make_sandbox(agent, request, case, summary)
    data = (folder / "traces" / f"{case_id}.json").read_bytes()
    raw = (folder / "trace-hashes.json").read_bytes()
    if sha256(raw) != summary["trace_manifest_sha256"]:
        raise ValueError(f"Изменён манифест {folder}")
    manifest = json.loads(raw)
    if sha256(data) != manifest[case_id]:
        raise ValueError(f"Изменён трейс {case_id}")
    snapshot = json.loads(data)
    adapter.trace = snapshot["trace"]
    report = analyze(original["trace_id"], snapshot["request"]["complaint"], adapter,
                     mode=original["mode"], limits=Limits(**original["limits"]),
                     model=model if original["mode"] != "baseline" else None, analysis_id=original["analysis_id"])
    return with_document_path(report, snapshot) if summary.get("document_path") else report


def replay_scenarios(folder, mode, agent, gold, model):
    originals = iter(scenario_reports(folder, mode))

    def recorded(*args, **kwargs):
        return analyze(*args, **kwargs, analysis_id=next(originals)["analysis_id"])

    results = scenarios(agent, gold, mode, model if mode != "baseline" else None, analyze=recorded)
    return [leg["report"] for row in results for leg in row["chain"] if "report" in leg]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("analysis_id")
    parser.add_argument("--run", type=Path, help="Папка прогона, по умолчанию поиск в benchmarks/harness/results")
    archive = Path.home() / "Downloads" / f"junkie-{JUNKIE_COMMIT}.zip"
    parser.add_argument("--junkie", type=Path, default=os.getenv("JUNKIE_ZIP", str(archive)))
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    folders = [args.run] if args.run else (
        path.parent for path in sorted((HARNESS / "results").glob("*/predictions.jsonl"))
    )
    for folder in folders:
        rows = jsonl(folder / "predictions.jsonl")
        for mode in ("baseline", "service"):
            if (folder / f"scenarios-{mode}.json").exists():
                rows.extend(scenario_reports(folder, mode))
        old = next((r for r in rows if r["analysis_id"] == args.analysis_id), None)
        if old:
            break
    else:
        parser.error("Нет такого analysis_id в сохранённых запусках")
    try:
        model = recorded_model(folder)
        summary = json.loads((folder / "summary.json").read_bytes())
        agent_path = agent_file(summary)
        if sha256(agent_path.read_bytes()) != summary["agent_dev_sha256"]:
            raise ValueError(f"Запросы агента {agent_path} отличаются от сводки")
        agent = make_agent(Corpus(args.junkie, args.cache), summary.get("suite", "dev"))
        gold = {row["id"]: row for row in jsonl(agent_path)}
        if "id" in old:
            new = replay_dev(folder, old, agent, gold, model)
        else:
            reports = replay_scenarios(folder, old["mode"], agent, gold, model)
            new = next(r for r in reports if r["analysis_id"] == old["analysis_id"])
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    changed = differences(old, new)
    if changed:
        parser.exit(1, "Различаются поля " + ", ".join(changed) + "\n")
    print("Разбор совпал с записью", args.analysis_id)
    print(render(new))


if __name__ == "__main__":
    main()
