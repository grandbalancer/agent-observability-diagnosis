"""Находим значения из объяснения в более ранних ответах инструментов."""

import json
import re

from .project import digest, original_path


def strings(data):
    stack = [("", data)]
    while stack:
        path, value = stack.pop()
        if isinstance(value, dict):
            for key, child in value.items():
                part = key.replace("~", "~0").replace("/", "~1")
                stack.append((f"{path}/{part}", child))
        elif isinstance(value, list):
            stack.extend((f"{path}/{i}", child) for i, child in enumerate(value))
        elif isinstance(value, str):
            yield path, value


def output_data(value):
    if not isinstance(value, str):
        return value
    try:
        return json.loads(value)
    except (ValueError, RecursionError):
        return None


def references(trace, profile, indices, proposal):
    if not profile.reference_steps:
        return []
    terms = {v for v in re.findall(r"[\w-]{6,}", proposal.reason) if any(c.isdigit() for c in v)}
    if not terms:
        return []
    found = {}
    for i, step in enumerate(trace["steps"][:proposal.step - 1]):
        if step["name"] not in profile.reference_steps or step["error"]:
            continue
        raw = step["output"]
        base = original_path(profile, f"/steps/{i}/output", indices)
        for path, value in strings(output_data(raw)):
            if value not in terms:
                continue
            if value in found:
                found[value] = None
                continue
            fact = {"step": i + 1, "quote": value}
            if isinstance(raw, str):
                fact.update(path=base, pointer=path, sha256=digest(raw))
            else:
                fact.update(path=base + path, sha256=digest(value))
            found[value] = fact
    return [fact for fact in found.values() if fact]
