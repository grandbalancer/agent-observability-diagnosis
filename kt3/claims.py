"""CLI перепроверки сохранённых отчётов бенчмарка Junkie."""
from .common import sha256
from .adapters.junkie_schema import TYPES
from .evidence import verify_citation
from .adapters.junkie_claims import supported


def main():
    """Независимая перепроверка по сохранённому прогону, без источников gold."""
    import argparse
    import json
    from pathlib import Path
    from .score import valid_report

    parser = argparse.ArgumentParser(description=main.__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--mode", default="service")
    args = parser.parse_args()
    summary = json.loads((args.run / "summary.json").read_bytes())
    raw_manifest = (args.run / "trace-hashes.json").read_bytes()
    if sha256(raw_manifest) != summary["trace_manifest_sha256"]:
        parser.exit(1, "Изменён манифест трейсов\n")
    manifest = json.loads(raw_manifest)
    artifacts = {}
    for case, digest in manifest.items():
        raw = (args.run / "traces" / f"{case}.json").read_bytes()
        if sha256(raw) != digest:
            parser.exit(1, f"Изменён артефакт {case}\n")
        artifacts[case] = json.loads(raw)
    checked, failed = 0, []
    with (args.run / "predictions.jsonl").open(encoding="utf-8") as predictions:
        for line in predictions:
            report = json.loads(line)
            if report["mode"] != args.mode:
                continue
            checked += 1
            artifact = artifacts[report["id"]]
            if (report.get("failure_types", TYPES) != TYPES
                    or report["trace_id"] != artifact["trace"]["trace_id"]
                    or not valid_report(report, schema_version=summary["schema_version"])
                    or any(not verify_citation(artifact, c) for c in report["citations"])
                    or ("fail" in report["step_verdicts"].values() and not supported(report, artifact))):
                failed.append((report["id"], report["repeat"]))
    print(f"Проверено отчётов: {checked}. Отклонено: {len(failed)}. {failed}")
    return int(not checked or bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
