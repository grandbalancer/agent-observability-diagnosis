"""Сверка входных данных перед защитой без чтения прогнозов диагноста."""

import argparse
import re
from collections import Counter

from benchmarks.harness.common import AGENT_EVAL, SERVICE_EVAL, jsonl, sha256

DEFENSE = SERVICE_EVAL / "defense"


def normalize(text: str) -> str:
    return " ".join(re.findall(r"[^\W_]+", text.casefold().replace("ё", "е")))


def messages(rows) -> set[str]:
    texts = {normalize(row["query"]) for row in rows}
    texts.update(normalize(turn["content"]) for row in rows for turn in row["context"])
    return texts


def mechanisms(cases) -> set[str]:
    ids = set()
    for case in cases:
        faults = case["injection"] or []
        if isinstance(faults, dict):
            faults = [faults]
        ids.update(fault["id"] for fault in faults)
    return ids


def search_target(row):
    expected = row["expected"]
    return (row["user_id"], sorted(expected["relevant_doc_ids"]), expected["filters"],
            expected["order_by"], expected["has_more"])


def compare(queries, cases, *, pairs=False) -> None:
    original = jsonl(AGENT_EVAL / "dev.jsonl")
    dev = jsonl(SERVICE_EVAL / "dev.jsonl") + jsonl(SERVICE_EVAL / "dev15/dev.jsonl")
    holdout = jsonl(SERVICE_EVAL / "holdout/holdout-1.4.jsonl")
    if pairs:
        dev += jsonl(DEFENSE / "cases.jsonl")
        original += jsonl(DEFENSE / "agent.jsonl")
    old_groups = {case["agent_case"]["junkie_group_id"] for case in dev + holdout}
    groups = Counter(row["group_id"] for row in queries)
    faults = mechanisms(cases)
    targets = [search_target(row) for row in original if row["expected"]["action"] == "search"]
    searches = [row for row in queries if row["expected"]["action"] == "search"]
    same = [row["id"] for row in searches if search_target(row) in targets]
    print("Разных запросов", len({normalize(row["query"]) for row in queries}), "из", len(queries))
    print("Совпадений с прежними запросами и репликами", len(messages(queries) & messages(original)))
    print("Групп", len(groups), "крупнейшая", groups.most_common(1)[0])
    print("Запросов из прежних групп", sum(groups[g] for g in old_groups))
    print("Знакомых механизмов", len(faults & mechanisms(dev + holdout)), "из", len(faults))
    print("Из них встречались на КТ4", len(faults & mechanisms(holdout)))
    print("Совпали условия поиска", len(same), "из", len(searches), *same)


def denominators(cases) -> None:
    failures = [c for c in cases if c["expected"]["failure_type"] != "none"]
    m1 = {c["id"] for c in failures if c["expected"]["score_type_step"]}
    m3 = {c["id"] for c in failures if c["historical"]["confirmable"]}
    gold = {c["id"] for c in cases if c.get("clean_run") == "junkie_gold"}
    visible = Counter()
    for case in cases:
        expected = case["expected"]
        for step, verdict in expected["step_verdicts"].items():
            if verdict != "absent" and step not in expected["unobservable_steps"]:
                visible[verdict] += 1
    print("Состав", dict(Counter(c["failure_class"] for c in cases)))
    print("junkie_gold", len(gold), "в M1", len(gold & m1), "в M3", len(gold & m3))
    print("M1", len(m1), "M3", len(m3), "только в M1", *sorted(m1 - m3))
    print("M2", sum(visible.values()), "M2_failed_steps", visible["fail"])
    print("M5", sum(not all(c["trace_variant"].values()) for c in cases))
    print("M6", len(cases) - len(failures), "M6_false_none", len(failures))
    print("M7_required", sum(len(set(c["expected"]["must_cite"])) for c in cases))
    print("M8, M9 и передача инженеру", len(cases))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", action="store_true")
    args = parser.parse_args()
    folder = SERVICE_EVAL / "pairs" if args.pairs else DEFENSE
    manifest = folder / "SHA256SUMS"
    print("SHA-256 манифеста", sha256(manifest.read_bytes()))
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split()
        if sha256((folder / name).read_bytes()) != digest:
            raise SystemExit(f"Изменился файл {name}")
    cases = jsonl(folder / "cases.jsonl")
    compare(jsonl(folder / "agent.jsonl"), cases, pairs=args.pairs)
    denominators(cases)


if __name__ == "__main__":
    main()
