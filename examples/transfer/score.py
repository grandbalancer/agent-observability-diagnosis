"""Сравниваем два прогона по одним и тем же ID после сохранения прогнозов."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

from diagnose.common import jsonl
from diagnose.model import fingerprint
from diagnose.project import digest, model_data, normalize
from diagnose.service import Project
from examples.retail.dataset import sources
from examples.retail.dataset import trace as dialogue
from examples.transfer.export import (
    CUSTOMERS,
    ENVIRONMENTS,
    TEAMS,
    customers,
    inputs,
    read_file,
    select,
)
from examples.transfer.export import key as trace_key


def cases(folder, domain):
    if domain in ("airline", "retail"):
        data = sources(folder / domain, domain)
        rows = [dialogue(key, item["messages"]) for key, item in data.items()]
        profile = "incident"
    else:
        rows = select(folder, domain)
        entries = {entry[2].stem: entry for entry in inputs(folder, domain)}
        data = {r["trace_id"]: read_file(entries[r["trace_id"]]) for r in rows}
        profile = "team" if domain in TEAMS else "interaction"
        if domain in CUSTOMERS:
            profile = "incident"
    project = Project.load(Path(f"profiles/{profile}.json"))
    traces = {}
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
        traces[key] = normalize(row, project.profile)
    return project.profile, traces, gold


def by_id(path, traces):
    rows = jsonl(path)
    result = {r["trace_id"]: r for r in rows}
    if len(rows) != len(traces) or result.keys() != traces.keys():
        raise ValueError(f"Нужна одна запись для каждого запуска в {path}")
    return result


def validate_step(row, decision, size):
    step = row["root_step"]
    if row["status"] == "probable":
        if type(step) is not int or not 1 <= step <= size:
            raise ValueError(f"Некорректный номер шага {row['trace_id']}")
        if (decision["result"] != "accepted" or type(decision["proposed_step"]) is not int
                or decision["proposed_step"] != step):
            raise ValueError(f"Прогноз и журнал расходятся {row['trace_id']}")
    elif row["status"] != "unresolved" or step is not None or decision["result"] == "accepted":
        raise ValueError(f"Неожиданный статус разбора {row['trace_id']}")


def predictions(path, profile, traces, failed_check):
    rows = by_id(path, traces)
    decisions = by_id(path.with_name("decisions.jsonl"), traces)
    for key, trace in traces.items():
        row, decision = rows[key], decisions[key]
        request = model_data(trace, profile, "", {}, failed_check=failed_check)
        if (row["trace_sha256"] != digest(trace) or row["model_key"] != fingerprint(request)
                or decision["failed_check"] is not failed_check):
            raise ValueError(f"Не совпал трейс или режим запроса {key}")
        validate_step(row, decision, len(trace["steps"]))
    return {k: row["root_step"] for k, row in rows.items()}


def counts(answers, gold):
    covered = sum(i is not None for i in answers.values())
    exact = sum(i == gold[k] for k, i in answers.items())
    early = sum(i is not None and i < gold[k] for k, i in answers.items())
    return {"exact": exact, "wrong": covered - exact, "unresolved": len(gold) - covered,
            "early": early, "late": covered - exact - early,
            "precision": exact / covered if covered else None, "accuracy": exact / len(gold)}


def baselines(traces, gold):
    first = last = 0
    random = 0.0
    for key, trace in traces.items():
        steps = trace["steps"]
        user = next((i for i, s in enumerate(steps, 1) if s["name"] == "user"), 0)
        moves = [i for i, s in enumerate(steps, 1) if s["name"] == "assistant"]
        first += next((i for i in moves if i > user), None) == gold[key]
        last += moves[-1] == gold[key]
        if gold[key] in moves:
            random += 1 / len(moves)
    return {"first_response": first, "last_action": last, "expected_random": round(random, 4)}


def votes(runs, gold, threshold):
    answers = {}
    for key in gold:
        step, n = Counter(r[key] for r in runs).most_common(1)[0]
        answers[key] = step if n >= threshold else None
    return counts(answers, gold)


def by_customer(domain, a, b, gold):
    groups = defaultdict(list)
    for group, _, name in customers(domain):
        groups[group].append(trace_key(name))

    def average(answers):
        return mean(mean(answers[k] == gold[k] for k in keys) for keys in groups.values())

    return {"accounts": len(groups), "before": average(a), "after": average(b)}


def compare(folder, domain, before, after, repeats=None):
    profile, traces, gold = cases(folder, domain)
    a = predictions(before, profile, traces, False)
    b = predictions(after, profile, traces, True)
    result = {"total": len(gold), "baseline": baselines(traces, gold),
              "before": counts(a, gold), "after": counts(b, gold),
              "gained": sum(a[k] != v and b[k] == v for k, v in gold.items()),
              "lost": sum(a[k] == v and b[k] != v for k, v in gold.items())}
    if domain in CUSTOMERS:
        result["by_customer"] = by_customer(domain, a, b, gold)
    if repeats:
        if len({p.resolve() for p in [after, *repeats]}) != 3:
            raise ValueError("Нужны три разных прогона")
        runs = [b] + [predictions(path, profile, traces, True) for path in repeats]
        result["repeats"] = [counts(run, gold) for run in runs[1:]]
        result["majority"] = votes(runs, gold, 2)
        result["unanimous"] = votes(runs, gold, 3)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("domain", choices=["airline", "retail", *ENVIRONMENTS, *TEAMS, *CUSTOMERS])
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--repeats", type=Path, nargs=2, help="Два повтора второго режима")
    print(json.dumps(compare(**vars(parser.parse_args())), indent=2))


if __name__ == "__main__":
    main()
