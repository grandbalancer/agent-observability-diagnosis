"""Проверяем, какие правила профиля можно применить к примерам трейсов."""

import argparse
import json
from pathlib import Path

from .project import FIELDS, field, prepare_trace, redaction_targets
from .rules import ABSENT, check_calls, check_links
from .service import read_project, read_rows


def checks(profile):
    base = profile.model_copy(update={"links": [], "violations": [], "terminal_error": None})
    for link in profile.links:
        yield link.category, f"{link.source} и {link.target}", base.model_copy(update={"links": [link]})
    for rule in profile.violations:
        label = ", ".join(rule.when)
        if rule.step:
            label = f"{rule.step} {label}"
        yield rule.category, label, base.model_copy(update={"violations": [rule]})
    if profile.terminal_error:
        yield profile.terminal_error, "Ошибка последнего вызова", base.model_copy(
            update={"terminal_error": profile.terminal_error})


def measure(rule, row, trace, indices, stats, number):
    checked = set()
    if rule.links:
        findings, _ = check_links(row, trace, rule, indices, [], checked)
    else:
        findings = check_calls(row, trace, rule, indices, [], checked)
    if checked:
        stats["available"] += 1
    for status, label in [("probable", "triggered"), ("observed", "recovered")]:
        steps = [f["step"] for f in findings if f["status"] == status]
        if steps:
            stats[label] += 1
            stats["matches"].append({"row": number, "status": label, "steps": steps})


def missing_paths(paths, items):
    return {path for path in paths if all(field(item, path, ABSENT) is ABSENT for item in items)}


def check_profile(profile, rows):
    rules = list(checks(profile))
    counts = [{"category": code, "rule": name, "available": 0, "triggered": 0, "recovered": 0, "matches": []}
              for code, name, _ in rules]
    issues = []
    operations = set()
    missing_fields = set(profile.fields.values())
    missing_calls = set(profile.call.values())
    redactions = {path: 0 for path in profile.redact if path not in {"/complaint", "/source"}}
    empty = []
    coverage = {"query": 0, "final": 0, "input": 0, "output": 0}
    for number, row in enumerate(rows, 1):
        try:
            trace, indices = prepare_trace(row, profile)
        except (ValueError, TypeError) as error:
            issues.append({"row": number, "message": str(error)})
            continue
        operations.update(step["name"] for step in trace["steps"])
        missing_fields = missing_paths(missing_fields, [row])
        items = field(row, profile.fields.get("steps", FIELDS["steps"]))
        missing_calls = missing_paths(missing_calls, items)
        for path in redactions:
            if next(redaction_targets(trace, path), None):
                redactions[path] += 1
        for key in ("query", "final"):
            coverage[key] += trace[key] is not None
        for key in ("input", "output"):
            coverage[key] += any(step[key] is not None for step in trace["steps"])
        if all(step["input"] is None and step["output"] is None for step in trace["steps"]):
            empty.append(number)
        for (_, _, rule), stats in zip(rules, counts):
            measure(rule, row, trace, indices, stats, number)
    result = {
        "total": len(rows), "valid": len(rows) - len(issues), "issues": issues, "rules": counts, "coverage": coverage,
        "operations": sorted(operations), "reference_steps": sorted(operations.intersection(profile.reference_steps)),
        "missing_fields": sorted(missing_fields), "missing_calls": sorted(missing_calls), "empty_steps": empty,
        "model_only": sorted(profile.taxonomy.keys() - {code for code, _, _ in rules}),
    }
    if redactions:
        result["redaction_coverage"] = redactions
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        profile, _ = read_project(args.project)
        rows = read_rows(args.input)
        if not rows:
            parser.error("Нужен хотя бы один трейс")
        print(json.dumps(check_profile(profile, rows), ensure_ascii=False, indent=2))
    except (OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
