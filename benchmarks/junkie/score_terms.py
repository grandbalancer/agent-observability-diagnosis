"""Совпадения токенов в двух поисковых запросах E20 без фильтров."""

import argparse
import json
from pathlib import Path

from benchmarks.harness.common import JUNKIE_COMMIT

from .engine import Engine
from .prepare import COMMIT


def inspect_query(engine, case, run):
    args = run["arguments"]
    page = engine.archive.search(**args, user_id=case["user_id"])
    ids = [doc["doc_id"] for doc in page["results"]]
    if (ids != run["result_doc_ids"] or page["has_more"] != run["has_more"]
            or page["read_doc_ids"] != case["read_doc_ids"]):
        raise ValueError("Результат поиска отличается от сохранённого в E20")

    terms = engine.tokenize(args["query"])
    index = engine.archive.documents
    # Для непустого запроса E20 балл BM25 положителен при хотя бы одном совпадении.
    positive = sum(any(term in index[doc]["terms"] for term in terms) for doc in page["read_doc_ids"])
    documents = {}
    for doc in (case["target"], "doc_075", "doc_079"):
        record = index[doc]
        filename = engine.tokenize(Path(record["path"]).name)
        documents[doc] = {
            "rank_in_top5": ids.index(doc) + 1 if doc in ids else None,
            "counts": {t: record["terms"][t] for t in terms if t in record["terms"]},
            "in_filename": [t for t in terms if t in filename],
        }
    return {"query": args["query"], "terms": terms, "positive": positive, "documents": documents}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", type=Path, required=True)
    parser.add_argument("--corpus", type=Path, required=True)
    args = parser.parse_args()
    case = json.loads((Path(__file__).parent / "measurements/e20/results.json").read_bytes())
    if (case["code_commit"], case["corpus_commit"]) != (COMMIT, JUNKIE_COMMIT):
        parser.error("Версии Junkie и корпуса должны совпадать с E20")
    engine = Engine(args.code, args.corpus)
    runs = [inspect_query(engine, case, r) for r in case["runs"] if not r["arguments"]["filters"]]
    print(json.dumps(runs, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
