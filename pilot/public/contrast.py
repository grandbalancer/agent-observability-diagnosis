"""Первое расхождение повторов Junkie и проверка замен через локальный Service."""
import argparse
import json
import sys
from collections import defaultdict
from copy import deepcopy
from pathlib import Path

from public_replay import archives_for
from public_source import CODE, DIGEST, digest


def outcome(row):
    return {"action": row["action"], "result_doc_ids": sorted(set(row["result_doc_ids"]))}


def groups(records):
    """Внутри одного закреплённого корпуса различаться могут только ID запуска."""
    by_input = defaultdict(dict)
    seen = set()
    for record in records:
        row, session, run = record["row"], record["session"], record["run"]
        tid = row["trace_id"]
        if tid in seen or tid != session["id"] or tid != row["id"]:
            raise ValueError("Повторный или несовпадающий trace_id")
        seen.add(tid)
        key = json.dumps([dict(session, id=None), dict(run, run_id=None)], sort_keys=True)
        if run["run_id"] in by_input[key]:
            raise ValueError("Повтор в одной серии")
        by_input[key][run["run_id"]] = record
    return [list(group.values()) for group in by_input.values()]


def differences(a, b, prefix=""):
    for key in sorted(a.keys() | b.keys()):
        name = prefix + key
        if isinstance(a.get(key), dict) and isinstance(b.get(key), dict):
            yield from differences(a[key], b[key], name + ".")
        elif key not in a or key not in b or a[key] != b[key]:
            yield name


def searches(row):
    return {f"search[{i}]": dict(c["arguments"], fuzzy=c.get("filename_fallback", False))
            for i, c in enumerate(row["trace"]["calls"], 1) if c["name"] == "search_documents"}


def events(row):
    # В Service выбор кандидата вызывается после поисков, до открытия документа.
    trace = row["trace"]
    plan, *choice = trace["model_steps"]
    calls = trace["calls"]
    pos = next((i for i, c in enumerate(calls) if c["name"] == "get_document"), len(calls))
    for step in [plan, *calls[:pos], *choice, *calls[pos:]]:
        if "purpose" in step:
            keys = ("purpose", "prompt_sha256", "input_sha256", "input")
            yield "model." + step["purpose"], [step[k] for k in keys], step["output"], step["span_id"]
        else:
            keys = ("name", "arguments", "filename_fallback")
            result = {k: v for k, v in step.items() if k not in (*keys, "span_id", "duration_ms")}
            yield "tool." + step["name"], [step.get(k) for k in keys], result, step["span_id"]


def runner(root, records, *, expected_digest=DIGEST):
    if digest(root) != expected_digest or any(r["run"]["git_commit"] != CODE for r in records):
        raise ValueError("Нужна закреплённая версия Junkie и корпуса")
    sys.path.insert(0, str(root.resolve()))
    from junkie.service import Service
    from kt4.replay import RecordedModel

    archives = archives_for(root, {r["session"]["fixture_id"] for r in records})

    def run(record, steps):
        # Для следующих шагов доступны только исходные ответы этого запуска.
        # RecordedModel проверяет роль и оба отпечатка до выдачи ответа.
        client = RecordedModel([{"trace": {"model_steps": steps}}])
        params = dict(record["session"])
        params.pop("id")
        archive = archives[params.pop("fixture_id")].clone()
        service = Service(archive, "Junkie", client=client)
        return service.query(**params)

    return run


def intervene(record, peer, run, purpose, field):
    row = record["row"]
    steps = deepcopy(row["trace"]["model_steps"])
    index = next(i for i, step in enumerate(steps) if step["purpose"] == purpose)
    source = peer["trace"]["model_steps"][index]["output"]
    if field is None:
        steps[index]["output"] = source
    else:
        target = steps[index]["output"]
        *path, key = field.split(".")
        for name in path:
            target, source = target[name], source[name]
        if key in source:
            target[key] = source[key]
        else:
            del target[key]
    check = {"field": field}
    try:
        changed = run(record, steps)
    except ValueError as exc:
        if str(exc) not in {"Unexpected model call", "Model input or prompt changed"}:
            raise
        return dict(check, effect="blocked")
    if changed["status"] != "ok":
        return dict(check, effect="failed")
    if outcome(changed) == outcome(peer):
        effect = "reproduced"
    elif outcome(changed) == outcome(row):
        effect = "unchanged"
    else:
        effect = "other"
    return dict(check, effect=effect, search_fields=list(differences(searches(row), searches(changed))))


def compare(record, peer, run):
    row = record["row"]
    result = {"peer_trace_id": peer["trace_id"], "tests": []}
    for (name, x, a, sid), (_, y, b, other_sid) in zip(events(row), events(peer)):
        if x != y:
            break
        if a == b:
            continue
        fields = list(differences(a, b))
        result.update(step=name, span_id=sid, peer_span_id=other_sid, fields=fields,
                      search_fields=list(differences(searches(row), searches(peer))))
        if name.startswith("model."):
            # При нескольких различиях отдельно проверяем всё решение (field=null).
            for field in fields + ([None] if len(fields) > 1 else []):
                result["tests"].append(intervene(record, peer, run, name.split(".")[1], field))
        return result
    return dict(result, step=None)


def diagnose(group, run):
    for record in group:
        row = record["row"]
        actual = run(record, row["trace"]["model_steps"])
        for step in actual["trace"]["calls"]:
            step.pop("duration_ms", None)
        saved = deepcopy(row["trace"])
        for step in saved["calls"] + saved["model_steps"]:
            step.pop("span_id")
        if actual["status"] != "ok" or actual["trace"] != saved or outcome(actual) != outcome(row):
            raise ValueError("Не воспроизведён исходный запуск " + row["trace_id"])
    for record in group:
        row = record["row"]
        peers = [r["row"] for r in group if r is not record]
        observed = outcome(row)
        comparisons = [compare(record, p, run) for p in peers if outcome(p) != observed]
        proposal = None
        if len(peers) != 2:
            reason = "not_three_runs"
        elif not comparisons:
            reason = "same_outcome"
        elif outcome(peers[0]) != outcome(peers[1]):
            reason = "peers_disagree"
        else:
            reason, proposal = "peers_agree", outcome(peers[0])
        hits = [t["field"] for c in comparisons for t in c["tests"] if t["effect"] == "reproduced"]
        yield dict(trace_id=row["trace_id"], observed=observed, proposal=proposal, reason=reason,
                   reproduced_fields=sorted(set(hits) - {None}), decision_only=bool(hits) and not any(hits),
                   comparisons=comparisons)


def describe(outcome):
    return outcome["action"] + " (" + (", ".join(outcome["result_doc_ids"]) or "без документов") + ")"


def explain(item, index):
    print("Запуск", item["trace_id"], "дал", describe(item["observed"]))
    effects = {"reproduced": "получен итог повтора", "blocked": "для вызова модели нет записи с таким входом",
               "failed": "повтор не выполнен", "unchanged": "итог прежний", "other": "получен третий итог"}
    for c in item["comparisons"]:
        peer = index[c["peer_trace_id"]]
        print("Повтор", peer["trace_id"], "дал", describe(peer["observed"]))
        if c["step"] is None:
            print("Нет различающихся выходов на одинаковом входе.")
            continue
        print("Первое расхождение на одинаковом входе в", c["step"], "по", ", ".join(c["fields"]))
        print("  span_id запуска и повтора", c["span_id"], c["peer_span_id"])
        print("  Изменения в поиске", ", ".join(c["search_fields"]) or "отсутствуют")
        for test in c["tests"]:
            print("  Замена", test["field"] or "всего решения", "→", effects[test["effect"]])
    if item["proposal"]:
        print("Вариант по двум другим запускам", describe(item["proposal"]))
    elif item["reason"] == "same_outcome":
        print("Во всех трёх запусках совпали действие и множество документов.")
    else:
        print("Нет единого альтернативного итога по двум другим запускам.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--root", type=Path, help="проверить записи с исходниками Junkie в ROOT")
    mode.add_argument("--trace-id", help="показать один запуск из готового файла прогнозов")
    args = parser.parse_args()
    rows = list(map(json.loads, args.jsonl.read_text().splitlines()))
    if args.trace_id:
        index = {item["trace_id"]: item for item in rows}
        if args.trace_id not in index:
            parser.error("Неизвестный trace_id")
        explain(index[args.trace_id], index)
    else:
        run = runner(args.root, rows)
        for group in groups(rows):
            for item in diagnose(group, run):
                print(json.dumps(item, ensure_ascii=False, sort_keys=True))
