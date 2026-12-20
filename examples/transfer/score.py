"""Сравниваем два прогона по одним и тем же ID после сохранения прогнозов."""

import argparse
import json
from pathlib import Path

from diagnose.common import jsonl
from diagnose.project import digest, normalize
from diagnose.service import Project
from examples.retail.dataset import sources
from examples.transfer.export import inputs, read_file, select


def cases(folder, domain):
    if domain in ("airline", "retail"):
        from examples.retail.dataset import trace

        data = sources(folder / domain, domain)
        rows = [trace(key, item["messages"]) for key, item in data.items()]
        profile = "incident"
    else:
        rows = select(folder, domain)
        entries = {entry[2].stem: entry for entry in inputs(folder, domain)}
        data = {r["trace_id"]: read_file(entries[r["trace_id"]]) for r in rows}
        profile = "interaction"
    project = Project.load(Path(f"profiles/{profile}.json"))
    hashes = {}
    gold = {}
    for row in rows:
        key = row["trace_id"]
        example = data[key]
        index = example["metadata"]["annotation"]["critical_error_step"]
        if type(index) is not int or not 0 <= index < len(row["steps"]) or example["metadata"]["reward"] != 0:
            raise ValueError(f"Нет размеченного провала {key}")
        if example["messages"][index]["step"] != index:
            raise ValueError(f"Нарушена нумерация {key}")
        gold[key] = index + 1
        hashes[key] = digest(normalize(row, project.profile))
    return hashes, gold


def predictions(path, hashes):
    rows = jsonl(path)
    if len(rows) != len(hashes) or {r["trace_id"]: r["trace_sha256"] for r in rows} != hashes:
        raise ValueError(f"Не совпали входы в {path}")
    return {r["trace_id"]: r["root_step"] if r["status"] != "unresolved" else None for r in rows}


def counts(answers, gold):
    covered = sum(i is not None for i in answers.values())
    exact = sum(i == gold[k] for k, i in answers.items())
    return {"exact": exact, "wrong": covered - exact, "unresolved": len(gold) - covered,
            "precision": exact / covered if covered else None, "accuracy": exact / len(gold)}


def compare(folder, domain, before, after):
    hashes, gold = cases(folder, domain)
    a = predictions(before, hashes)
    b = predictions(after, hashes)
    return {"total": len(gold), "before": counts(a, gold), "after": counts(b, gold),
            "gained": sum(a[k] != v and b[k] == v for k, v in gold.items()),
            "lost": sum(a[k] == v and b[k] != v for k, v in gold.items())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("domain", choices=["airline", "retail", "alfworld", "webshop"])
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    print(json.dumps(compare(**vars(parser.parse_args())), indent=2))


if __name__ == "__main__":
    main()
