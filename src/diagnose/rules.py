"""Правила читают поля исходного трейса и связывают вызовы по именам и ключам."""

from .common import json_bytes
from .project import digest, field, original_path, tokens

ABSENT = object()
QUOTE_CHARS = 512


def proof(row, pointer, *, start=0, as_json=False):
    value = field(row, pointer, ABSENT)
    if value is ABSENT:
        raise ValueError(f"Поля {pointer} нет в трейсе")
    text = value if isinstance(value, str) and not as_json else json_bytes(value).decode()
    start = min(start, max(0, len(text) - QUOTE_CHARS))
    fact = {"path": pointer, "sha256": digest(value), "quote": text[start:start + QUOTE_CHARS]}
    if len(text) > QUOTE_CHARS:
        fact.update(offset=start, full_chars=len(text))
    return fact


def finding(step, category, reason, evidence, next_check, basis="rule"):
    return {"step": step, "category": category, "status": "probable", "basis": basis,
            "reason": reason, "evidence": evidence, "next": next_check}


def positions(steps, path):
    selector = tokens(path)[1]
    if selector.isdecimal():
        index = int(selector)
        return [index] if index < len(steps) else []
    return [i for i, step in enumerate(steps) if step["name"] == selector]


def at(path, index):
    return f"/steps/{index}/" + path.split("/", 3)[3]


def shared_target(trace, profile, path):
    index = int(tokens(path)[1])
    return sum(index in positions(trace["steps"], link.target) and at(link.target, index) == path
               for link in profile.links) > 1


def resolve(trace, link, missing):
    steps = trace["steps"]
    targets = positions(steps, link.target)
    if not targets:
        missing.append(f"Нет вызова для {link.target}")
    for target in targets:
        source = link.source
        if source.startswith("/steps/"):
            candidates = [i for i in positions(steps, source) if i < target]
            if link.match:
                left, right = link.match
                key = field(steps[target], right)
                candidates = [i for i in candidates if key is not None and
                              json_bytes(field(steps[i], left)) == json_bytes(key)]
            if len(candidates) != 1:
                missing.append(f"Для шага {target + 1} не удалось однозначно выбрать источник {source}")
                continue
            if steps[candidates[0]]["error"] and tokens(source)[2] == "output":
                missing.append(f"Шаг {candidates[0] + 1} завершился ошибкой. Его результат нельзя взять за образец")
                continue
            source = at(source, candidates[0])
        yield target, link.model_copy(update={"source": source, "target": at(link.target, target)})


def observation(item, explanation, *evidence):
    item["status"] = "observed"
    item["reason"] = item["reason"].rstrip(".") + ". " + explanation
    item["evidence"].setdefault("related", []).extend(evidence)


def link_evidence(row, source, target):
    left, right = field(row, source), field(row, target)
    # Строка "75" и число 75 должны различаться и в цитатах.
    as_json = type(left) is not type(right)
    start = 0
    if not as_json and isinstance(left, (str, list, dict)):
        if not isinstance(left, str):
            left, right = json_bytes(left).decode(), json_bytes(right).decode()
        # Показываем место расхождения, даже когда начало строки совпадает.
        block = QUOTE_CHARS // 2
        while start < min(len(left), len(right)) and left[start:start + block] == right[start:start + block]:
            start += block
        start = max(0, start - block // 2)
    evidence = proof(row, target, start=start, as_json=as_json)
    evidence["source"] = proof(row, source, start=start, as_json=as_json)
    return evidence


def check_links(row, trace, profile, indices, missing, checked):
    findings, edits = [], []
    if trace.get("order_ambiguous"):
        return findings, edits
    for rule in profile.links:
        previous = {}
        for index, link in resolve(trace, rule, missing):
            left, right = field(trace, link.source), field(trace, link.target)
            if left is None or right is None:
                missing.append(f"Для сравнения нужны оба поля {link.source} и {link.target}")
                continue
            checked.add(index + 1)
            target = original_path(profile, link.target, indices)
            if json_bytes(left) == json_bytes(right):
                if previous.get(link.source) and not trace["steps"][index]["error"]:
                    note = f"На шаге {index + 1} значение уже совпало. Влияние на итог неизвестно."
                    for item in previous.pop(link.source):
                        observation(item, note, proof(row, target))
                continue
            evidence = link_evidence(row, original_path(profile, link.source, indices), target)
            next_check = rule.next_check or f"Проверить, как формируется поле {evidence['path']}."
            findings.append(finding(index + 1, rule.category, profile.taxonomy[rule.category], evidence, next_check))
            if link.outcome and digest(field(trace, link.outcome)) == digest(left):
                result = proof(row, original_path(profile, link.outcome, indices))
                observation(findings[-1], "Итог уже совпал с ожидаемым значением.", result)
            elif link.outcome:
                edits.append(link)
            elif link.match:
                previous.setdefault(link.source, []).append(findings[-1])
    return findings, edits


def conditions(row, base, values):
    actual = [field(row, base + path, ABSENT) for path in values]
    if any(value is ABSENT for value in actual):
        return None
    return all(json_bytes(x) == json_bytes(y) for x, y in zip(actual, values.values()))


def retry_key(number, rule, step, trace):
    if not rule.recovered_when or trace.get("order_ambiguous") or step["input"] in (None, "", [], {}):
        return None
    return number, step["name"], digest(step["input"])


def terminal_failure(row, trace, profile, indices, checked):
    if not profile.terminal_error or trace.get("order_ambiguous"):
        return None
    last = len(trace["steps"])
    pointer = original_path(profile, f"/steps/{last - 1}/error", indices)
    if field(row, pointer, ABSENT) is ABSENT:
        return None
    checked.add(last)
    if trace["steps"][-1]["error"]:
        return finding(last, profile.terminal_error, "Последний вызов вернул ошибку.", proof(row, pointer),
                       "Проверить ответ инструмента и условия повторного вызова.")
    return None


def check_calls(row, trace, profile, indices, missing, checked):
    pending = {}
    findings = []
    for i, step in enumerate(trace["steps"]):
        base = original_path(profile, f"/steps/{i}", indices)
        for number, rule in enumerate(profile.violations):
            if rule.step is not None and rule.step != step["name"]:
                continue
            violated = conditions(row, base, rule.when)
            key = retry_key(number, rule, step, trace)
            if key and not violated and not step["error"] and conditions(row, base, rule.recovered_when):
                checked.add(i + 1)
                for item in pending.pop(key, []):
                    facts = [proof(row, base + path) for path in rule.recovered_when]
                    observation(item, f"На шаге {i + 1} повтор с теми же аргументами прошёл проверку.", *facts)
                continue
            if violated is None:
                if rule.step:
                    missing.append(f"На шаге {i + 1} не хватает полей для проверки {rule.category}")
                continue
            checked.add(i + 1)
            if violated:
                facts = [proof(row, base + path) for path in rule.when]
                item = finding(i + 1, rule.category, profile.taxonomy[rule.category],
                               dict(facts[0], related=facts[1:]), rule.next_check)
                findings.append(item)
                if key is not None:
                    pending.setdefault(key, []).append(item)
    if failure := terminal_failure(row, trace, profile, indices, checked):
        findings.append(failure)
    return findings


def check_adapter(inspection, profile, indices, missing):
    missing.extend(inspection.missing)
    for item in inspection.findings:
        if (item.category not in profile.taxonomy or not 1 <= item.step <= len(indices)
                or not item.reason.strip()):
            missing.append("Проверка вернула неизвестный шаг или тип сбоя")
            continue
        base = original_path(profile, f"/steps/{item.step - 1}", indices)
        if not item.path.startswith(base + "/") or field(inspection.trace, item.path, ABSENT) is ABSENT:
            missing.append(f"Нет ссылки на наблюдение для шага {item.step}")
            continue
        yield finding(item.step, item.category, item.reason, proof(inspection.trace, item.path),
                      item.next_check, basis="adapter")
