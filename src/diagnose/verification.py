"""Сравниваем результат до и после замены одного аргумента."""

from copy import deepcopy

from .project import digest, field, tokens
from .replay import calls, matches, run, unchanged_answer
from .rules import resolve


def replace(actions, path, value):
    result = deepcopy(actions)
    node = result
    parts = tokens(path)[1:]
    for key in parts[:-1]:
        node = node[int(key)] if isinstance(node, list) else node[key]
    key = int(parts[-1]) if isinstance(node, list) else parts[-1]
    node[key] = value
    return result


def pair_problem(before, after, trace, index, outcome):
    for result in (before, after):
        if len(result["steps"]) != len(trace["steps"]):
            return "Повтор оборвался до конца списка вызовов"
        if digest(result["steps"][:index]) != digest(trace["steps"][:index]):
            return "Вызовы до проверяемого шага дали другой результат"
        if field(result, outcome) is None:
            return f"В результате повтора нет значения {outcome}"
    for i in range(index, len(trace["steps"])):
        earlier = before["steps"][i]["error"] and trace["steps"][i]["error"]
        if after["steps"][i]["error"] and (i == index or not earlier):
            return f"После замены шаг {i + 1} завершился ошибкой"
    return None


def count_failures(totals, before, after):
    if before.keys() != totals.keys() or after.keys() != totals.keys():
        return "Изменился набор проверок между запусками"
    for name, counts in totals.items():
        counts["before"] += not before[name]
        counts["after"] += not after[name]
    return None


def linked_fields(trace, profile):
    fields = {}
    for rule in profile.links:
        for _, link in resolve(trace, rule, []):
            left, right = field(trace, link.source), field(trace, link.target)
            if left is not None and right is not None:
                fields[link.source, link.target] = digest(left) == digest(right)
    return fields


def link_problem(original, trace, steps, profile):
    current = linked_fields(trace | {"steps": steps}, profile)
    for source, target in sorted(original.keys() | current.keys()):
        if not current.get((source, target)):
            return f"После замены не удалось подтвердить связь {source} и {target}"
    return None


def verify(runner, repo, trace, link, profile, timeout):
    if not profile.confirmation.sufficient():
        return {"problem": "Слишком мало повторов или слишком мягкие пороги для подтверждения"}
    index = int(tokens(link.target)[1])
    actions = calls(trace)
    if actions[index]["name"] not in profile.tools:
        return {"problem": "Профиль не разрешает менять вход этого шага"}
    expected = field(trace, link.source)
    actual = field(trace, link.outcome)
    if actual is None:
        return {"problem": f"В исходном трейсе нет значения {link.outcome} для сравнения"}
    edited = replace(actions, link.target, expected)
    limits = profile.confirmation
    before_failed = after_failed = reproduced = 0
    pairs = []
    failures = {}
    original = linked_fields(trace, profile)
    review_final = False
    for i in range(limits.runs):
        before = run(runner, repo, trace, actions, timeout)
        matched = matches(before, trace)
        if i == 0 and not matched:
            return {"problem": "Исходный запуск отличается от трейса. Проверку остановили"}
        after = run(runner, repo, trace, edited, timeout)
        if problem := pair_problem(before, after, trace, index, link.outcome):
            return {"problem": problem}
        if problem := link_problem(original, trace, after["steps"], profile):
            return {"problem": problem}
        review_final |= unchanged_answer(before, after)
        if i == 0:
            failures = {k: {"before": 0, "after": 0} for k in before.get("checks", {})}
        if problem := count_failures(failures, before.get("checks", {}), after.get("checks", {})):
            return {"problem": problem}
        if pairs and limits.high == limits.runs and limits.low == 0 and digest(after) != pairs[0]["after"]:
            return {"problem": "После одной и той же замены повторные запуски дали разные результаты"}
        old = field(before, link.outcome)
        new = field(after, link.outcome)
        reproduced += matched
        before_failed += digest(old) != digest(expected)
        after_failed += digest(new) != digest(expected)
        pairs.append({"before": digest(before), "after": digest(after), "matched": matched})
    checks_passed = not any(item["after"] for item in failures.values())
    result = {
        "runs": limits.runs, "before_failed": before_failed, "after_failed": after_failed, "reproduced": reproduced,
        "confirmed": reproduced >= limits.high and before_failed >= limits.high
                     and after_failed <= limits.low and checks_passed,
        "high": limits.high, "low": limits.low, "outcome": link.outcome, "expected": expected,
        "before": old, "after": new, "pairs": pairs,
    }
    if failures:
        result["check_failures"] = failures
    if review_final:
        result["review_final"] = True
    return result
