"""Сравнение каждого повтора и каждого звена сценария с исходным разбором."""
import argparse
import json
from pathlib import Path

from benchmarks.harness.common import HARNESS, jsonl, sha256
from benchmarks.harness.replay import differences, scenario_reports
from benchmarks.harness.suite import same_agent, source_version


def load(folder):
    rows = jsonl(folder / "predictions.jsonl")
    indexed = {(r["id"], r["mode"], r["repeat"]): r for r in rows}
    if len(indexed) != len(rows):
        raise ValueError("Дублируются номера повторов")
    for mode in ("baseline", "service"):
        if not (folder / f"scenarios-{mode}.json").exists():
            continue
        for i, row in enumerate(scenario_reports(folder, mode), 1):
            indexed["scenario", mode, i] = row
    return indexed


def snapshots(folder, summary):
    raw = (folder / "trace-hashes.json").read_bytes()
    if sha256(raw) != summary["trace_manifest_sha256"]:
        raise ValueError(f"Изменён манифест {folder}")
    result = {}
    for case, checksum in json.loads(raw).items():
        data = (folder / "traces" / f"{case}.json").read_bytes()
        if sha256(data) != checksum:
            raise ValueError(f"Изменён снимок {case}")
        item = json.loads(data)
        code = item["code_reference"]
        # Версию сверяем со своей сводкой. Остальные поля двух снимков сравниваем напрямую.
        if code is not None and code.pop("git_sha") != summary["agent_code_fingerprint"]:
            raise ValueError(f"Версия агента в снимке {case} отличается от сводки")
        result[case] = (item["source_manifest"], item["index_snapshot"], item["request"], code)
    return result


def check(source, replay):
    before, after = [json.loads((p / "summary.json").read_bytes()) for p in (source, replay)]
    for key in ("model_responses_sha256", "prompts", "limits", "taxonomy_sha256", "service_dev_sha256",
                "evidence_checks_sha256", "diagnostic_injection_sha256",
                "agent_dev_sha256", "corpus_sha256", "model_parameters"):
        if before[key] != after[key]:
            raise ValueError(f"Отличается {key}")
    if not same_agent(before["agent_code_fingerprint"], after["agent_code_fingerprint"]):
        raise ValueError("Отличается agent_code_fingerprint")
    if after["code_sha256"] != source_version() or after["model_kind"] != "recorded":
        raise ValueError("Проверьте версию кода и режим реплея")
    if snapshots(source, before) != snapshots(replay, after):
        raise ValueError("Источник, индекс, жалоба или версия кода агента изменились")
    old, new = load(source), load(replay)
    if old.keys() != new.keys():
        raise ValueError("Наборы разборов не совпадают")
    for mode, metrics in before["dev"].items():
        repeated = after["dev"][mode]
        original = [metrics["consensus"], *metrics["repeats"]]
        current = [repeated["consensus"], *repeated["repeats"]]
        for a, b in zip(original, current, strict=True):
            for metric in a.keys() | b.keys():
                # Длительность локального повтора отличается от времени вызова модели.
                if metric != "M10" and a.get(metric) != b.get(metric):
                    raise ValueError(f"Отличается {metric} в режиме {mode}")
    for key, row in old.items():
        changed = differences(row, new[key])
        if row["analysis_id"] != new[key]["analysis_id"] or changed:
            raise ValueError(f"Расхождение в {key}, поля {changed}")
    n = sum(case != "scenario" for case, _, _ in old)
    split = after.get("service_eval_split", "dev")
    print(f"Совпали все разборы набора {split} ({n}) и сценариев ({len(old) - n}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=HARNESS / "results" / "freeze")
    parser.add_argument("--replay", type=Path, required=True)
    args = parser.parse_args()
    check(args.source, args.replay)
