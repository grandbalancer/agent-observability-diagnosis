"""Применить правку к копии Junkie и оценить выдачу кодом команды."""
import argparse
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from shutil import copy2
from tempfile import TemporaryDirectory

from contrast import outcome, runner
from policy import series_key
from public_source import DIGEST, SNAPSHOTS, SOURCE, digest, files

PATCHED = "0ff56b753f4c5def2a9c3482bb55ff38b95a25614e6d2820abee4a3e8ab4f63e"


def read(path):
    return list(map(json.loads, path.read_text().splitlines()))


def apply_patch(root, work):
    if digest(root) != DIGEST:
        raise ValueError("Нужна исходная версия Junkie")
    for name in [*SOURCE, *SNAPSHOTS, "inputs.jsonl", *files(root)]:
        (work / name).parent.mkdir(parents=True, exist_ok=True)
        copy2(root / name, work / name)
    patch = Path(__file__).resolve().with_name("junkie.patch")
    subprocess.run(["git", "apply", patch], cwd=work, check=True, timeout=30)


def replay(root, records, work):
    apply_patch(root, work)
    run = runner(work, records, expected_digest=PATCHED)
    result = {}
    for record in records:
        row = record["row"]
        changed = run(record, row["trace"]["model_steps"])
        if changed["status"] != "ok":
            raise ValueError("Не удалось повторить " + row["trace_id"])
        result[row["trace_id"]] = changed
    return result


def measure(root, records, changed, trial, labels, plans):
    from eval.kt3.search import score_search

    docs = read(root / "eval/documents.jsonl")
    env = json.loads((root / "eval/fixtures/environment.json").read_text())
    keys = series_key(trial)
    predicted = {r["trace_id"]: r for r in read(plans)}
    if len(records) != len(keys) or not keys.keys() == changed.keys() == predicted.keys():
        raise ValueError("Изменился набор запусков")
    series = defaultdict(list)
    for r in records:
        tid = r["row"]["trace_id"]
        run, case = keys[tid]
        series[run].append((case, tid, r["row"], changed[tid]))
    total, effects, snippets = Counter(), [], []
    for run, rows in series.items():
        before, after = [score_search(labels, [dict(r[i], id=r[0]) for r in rows], docs, env) for i in (2, 3)]
        for case, tid, original, new in rows:
            proposal = predicted[tid]
            checks = {k: v for k, v in proposal["tests"].items() if k != "control"}
            if len(checks) > 1:
                raise ValueError("Нужен прогноз совместной замены " + tid)
            expected = next(iter(checks.values()), proposal["observed"])
            if outcome(new) != expected or outcome(original) != proposal["observed"]:
                raise ValueError("Итог отличается от проверки по плану " + tid)
            good = [all(s[case]["metrics"][m]["value"] != 0 for m in ("ActionAccuracy", "HitRate@5"))
                    for s in (before, after)]
            total.update(runs=1, before=good[0], after=good[1], restored=not good[0] and good[1],
                         regressed=good[0] and not good[1])
            for name, item in (("original", original), ("patched", new)):
                total[name + "_calls"] += len(item["trace"]["model_steps"])
                total[name + "_tools"] += len(item["trace"]["calls"])
                total[name + "_bad_sources"] += sum(
                    not (c["openable"] and c["snippet_supported"])
                    for c in item.get("observations", {}).get("source_checks", [])
                )
            if any(original.get(k) != new.get(k) for k in ("action", "result_doc_ids", "has_more")):
                effects.append({"case": case, "series": run, "trace_id": tid, "rule": next(iter(checks)),
                                "before": original["action"], "after": new["action"], "passed": good,
                                "documents": new["result_doc_ids"]})
            elif original.get("results") != new.get("results"):
                snippets.append({"case": case, "series": run, "trace_id": tid})
    return {"totals": total, "changed_questions": len({r["case"] for r in effects}),
            "changes": effects, "other_card_changes": snippets}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("trial", type=Path)
    parser.add_argument("plans", type=Path)
    parser.add_argument("--cases", type=Path, default=Path("kt2/agent_eval/dev.jsonl"))
    args = parser.parse_args()
    records = read(args.trial / "records.jsonl")
    with TemporaryDirectory() as temp:
        changed = replay(args.root, records, Path(temp))
        report = measure(args.root, records, changed, args.trial, read(args.cases), args.plans)
        print(json.dumps(report, indent=2))
