"""Сравнить два текста поиска с фильтрами из записи и из разметки Junkie."""

import argparse
import json
from collections import Counter
from pathlib import Path

from benchmarks.analysis.real_junkie import ARCHIVES
from benchmarks.harness.common import AGENT_EVAL, JUNKIE_COMMIT, jsonl

from .engine import Engine
from .prepare import COMMIT
from .traces import lookup

REPORTS = Path(__file__).parent / "measurements/review/complaints/predictions.jsonl"


def same_page(row, reference):
    return all(row[key] == reference[key] for key in ("result_doc_ids", "has_more"))


def compare(trace, report, expected, engine):
    # Engine загружает проверенную версию Junkie перед импортом правил.
    from junkie.rules import TYPE_WORDS

    call, = trace["calls"]
    args = call["arguments"]
    target, = expected["relevant_doc_ids"]
    user_id = trace["metadata"]["user_id"]
    mixed = next(t for t in report["trials"] if t["kind"] == "mixed")
    index = engine.archive.documents
    rows = []
    for source, filters in [("trace", args["filters"]), ("gold", expected["filters"])]:
        for text, query in [("original", args["query"]), ("mixed", mixed["change"]["query"])]:
            params = args | {"query": query, "filters": filters}
            page = engine.archive.search(**params, user_id=user_id)
            if page["read_doc_ids"] != call["read_doc_ids"]:
                raise ValueError("Список прочитанных документов отличается от записи")
            ids = [item["doc_id"] for item in page["results"]]
            rows.append({
                "filter_source": source, "text": text, "arguments": params,
                "target_passes_filters": engine.matches(index[target], filters),
                "after_filters": sum(engine.matches(index[i], filters) for i in page["read_doc_ids"]),
                "result_doc_ids": ids, "has_more": page["has_more"],
                "target_rank_in_top5": ids.index(target) + 1 if target in ids else None,
            })

    return {
        "trace_id": trace["trace_id"], "archive_sha256": ARCHIVES["full-02"],
        "code_commit": COMMIT, "corpus_commit": JUNKIE_COMMIT,
        "scope": "Archive.search", "target": target, "target_index_type": index[target].get("doc_type"),
        "user_id": user_id, "read_doc_ids": call["read_doc_ids"],
        "supported_types": sorted(TYPE_WORDS),
        "types_before_filter": Counter(index[i].get("doc_type") or "(missing)" for i in call["read_doc_ids"]),
        "matches_recorded_final": same_page(rows[0], trace["final"]),
        "matches_pilot_before": same_page(rows[0], report["before"]),
        "matches_pilot_mixed": same_page(rows[1], mixed["after"]),
        "runs": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", required=True, help="Номер запроса E20 или полный ID его трейса")
    for name in ("archives", "code", "corpus"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    trace = lookup(args.archives, args.trace, version="02")
    case = trace["trace_id"].rsplit("/", 1)[-1]
    if case != "E20" or trace["metadata"]["run_git_commit"] != COMMIT:
        parser.error("Контрольный опыт подготовлен для E20 из full-02")
    report = next(r["report"] for r in jsonl(REPORTS) if r["report"]["trace_id"] == trace["trace_id"])
    expected = next(r["expected"] for r in jsonl(AGENT_EVAL / "dev.jsonl") if r["id"] == case)
    results = compare(trace, report, expected, Engine(args.code, args.corpus))
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
