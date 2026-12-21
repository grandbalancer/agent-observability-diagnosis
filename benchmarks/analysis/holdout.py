"""Открытие holdout: сверка с манифестом и перевод схемы 1.2 в схему dev 1.4.

Исходный файл не меняется, его хеш остаётся в манифесте. Новый файл получает поле historical со
статусом и признаком подтверждаемости из схемы 1.2: на КТ-4 статус считается по прогонам.

--from-1.1 восстанавливает файл 1.2 из версии 1.1 (архив КТ-2 от 28.10): 1.2 отличается только
agent_reference, выровненным по эталону Junkie, как в dev 1.2. Результат принимается, только если
его хеш совпал с манифестом.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from benchmarks.harness.common import AGENT_EVAL, SERVICE_EVAL, jsonl, sha256

MANIFEST = SERVICE_EVAL / "holdout" / "manifest.json"
HISTORICAL = ("status", "confirmable")
REFERENCE_FIELDS = ("action", "relevant_doc_ids", "filters", "order_by", "has_more")


def dump(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")


def from_v11(path, target):
    junkie = {r["id"]: r["expected"] for r in jsonl(AGENT_EVAL / "dev.jsonl")}
    rows = jsonl(path)
    for row in rows:
        for key in REFERENCE_FIELDS:
            row["agent_reference"][key] = junkie[row["agent_case"]["junkie_id"]][key]
    data = dump(rows)
    expected = json.loads(MANIFEST.read_text(encoding="utf-8"))["sha256_plaintext"]
    if sha256(data) != expected:
        raise SystemExit("Восстановленный файл не совпал с манифестом 1.2")
    if target.exists():
        raise SystemExit(f"{target} уже существует")
    target.write_bytes(data)
    print(f"Восстановлен holdout 1.2: {target}, хеш совпал с манифестом")


def check(path):
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows = jsonl(path)
    problems = []
    if sha256(path.read_bytes()) != manifest["sha256_plaintext"]:
        problems.append("хеш не совпадает с манифестом")
    if len(rows) != manifest["n"]:
        problems.append(f"{len(rows)} кейсов вместо {manifest['n']}")
    if dict(Counter(r["failure_class"] for r in rows)) != manifest["counts"]:
        problems.append("состав классов отличается от манифеста")
    if {r["agent_case"]["junkie_group_id"] for r in rows} != set(manifest["junkie_group_ids"]):
        problems.append("группы Junkie отличаются от манифеста")
    return rows, problems


def convert(rows):
    result = []
    for row in rows:
        expected = {k: v for k, v in row["expected"].items() if k not in HISTORICAL}
        historical = {k: row["expected"][k] for k in HISTORICAL if k in row["expected"]}
        result.append({**row, "expected": expected, **({"historical": historical} if historical else {})})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("holdout", type=Path, help="Исходный holdout.jsonl версии 1.2")
    parser.add_argument("--out", type=Path, default=SERVICE_EVAL / "holdout" / "holdout-1.4.jsonl")
    parser.add_argument("--from-1.1", dest="v11", type=Path, help="Восстановить аргумент holdout из версии 1.1")
    args = parser.parse_args()
    if args.v11:
        from_v11(args.v11, args.holdout)
    rows, problems = check(args.holdout)
    if problems:
        parser.error("; ".join(problems))
    if args.out.exists():
        parser.error(f"{args.out} уже существует")
    args.out.write_bytes(dump(convert(rows)))
    print(f"Хеш совпал с манифестом. Схема 1.4: {args.out}, SHA-256 {sha256(args.out.read_bytes())}")
    print("Дальше: заполнить must_cite и holdout/evidence_checks.jsonl, затем")
    print(f"  python3 benchmarks/datasets/service_eval/scripts/validate.py --holdout {args.out} --holdout-original {args.holdout}")


if __name__ == "__main__":
    main()
