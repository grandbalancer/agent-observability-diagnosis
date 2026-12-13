"""Проверяем, что указанный шаг, цитата и ссылка на исходный код существуют."""

import json

from kt3.common import json_bytes
from kt3.runtime import ToolError

from .model import obtain
from .project import digest, field, model_data, normalize, original_path, snapshot
from .replay import replay


def decision(findings, allowed_steps):
    steps = {f["step"] for f in findings if f["status"] == "probable"}
    if len(steps) == 1 and steps.issubset(allowed_steps):
        return {"status": "probable", "root_step": steps.pop()}
    return {"status": "unresolved", "root_step": None}


def proof(row, profile, path):
    pointer = original_path(profile, path)
    value = field(row, pointer)
    return dict(path=pointer, sha256=digest(value), quote=json.dumps(value, ensure_ascii=False))


def rules(row, trace, profile, missing):
    steps = trace["steps"]
    base = profile.fields.get("steps", "/steps")
    for i, item in enumerate(field(row, base)):
        for rule in profile.violations:
            if all(field(item, path) == value for path, value in rule.when.items()):
                facts = [dict(path=f"{base}/{i}{path}", quote=value, sha256=digest(value))
                         for path, value in rule.when.items()]
                yield dict(step=i + 1, category=rule.category, status="probable", reason=profile.taxonomy[rule.category],
                           observation_id=item.get("id"),
                           evidence=dict(facts[0], related=facts[1:]), next=rule.next_check)
    if profile.terminal_error and steps and steps[-1]["error"]:
        evidence = proof(row, profile, f"/steps/{len(steps)-1}/error")
        yield dict(step=len(steps), category=profile.terminal_error, status="probable",
                   reason="Последний вызов вернул ошибку.", evidence=evidence,
                   next="Проверить ответ инструмента и условия повторного вызова.")
    for link in profile.links:
        left, right = field(trace, link.source), field(trace, link.target)
        if left is None or right is None:
            missing.append(f"Для сравнения нужны оба поля {link.source} и {link.target}")
        elif digest(left) != digest(right):
            evidence = proof(row, profile, link.target)
            evidence["source"] = proof(row, profile, link.source)
            yield dict(step=int(link.target.split("/")[2]) + 1, category=link.category, status="probable",
                       reason="Следующий шаг получил другое значение.", evidence=evidence,
                       next="Сверить вход вызова с результатом предыдущего шага.")


def citation(trace, proposal):
    if not 1 <= proposal.step <= len(trace["steps"]) or not proposal.quote.strip():
        return None
    step = trace["steps"][proposal.step - 1]
    for name in ("input", "output", "name"):
        value = step[name]
        if value is None:
            continue
        text = value if isinstance(value, str) else json_bytes(value).decode()
        position = text.find(proposal.quote)
        if position >= 0:
            return {"path": f"/steps/{proposal.step - 1}/{name}", "field": name, "sha256": digest(value),
                    "quote": proposal.quote, "offset": position}
    return None


def from_model(trace, proposal, profile, files, missing):
    if not proposal.step:
        return None
    evidence = citation(trace, proposal)
    if not evidence or proposal.category not in profile.taxonomy or not proposal.reason.strip():
        missing.append("Не удалось проверить шаг, цитату или тип сбоя из ответа модели")
        return None
    evidence["path"] = original_path(profile, evidence["path"])
    if proposal.file or proposal.line:
        src = files.get(proposal.file)
        if src and 0 <= proposal.line - src["start"] < len(src["lines"]):
            evidence["code"] = {"file": proposal.file, "line": proposal.line, "sha256": src["sha256"],
                                "text": src["lines"][proposal.line - src["start"]]}
        else:
            missing.append("Ссылка модели на код вне доступного фрагмента. Приводим только трейс")
    return dict(step=proposal.step, category=proposal.category, status="probable",
                reason=proposal.reason, next=proposal.next_check, evidence=evidence)


def analyze(row, profile, *, complaint="", repo=None, records=None, model=None, runner=None):
    trace = normalize(row, profile)
    files, problem = snapshot(repo, trace["sha"], profile.source)
    missing = [problem] if problem else []
    findings = list(rules(row, trace, profile, missing))
    if model is None and records is None and not (profile.links or profile.terminal_error or profile.violations):
        missing.append("В профиле нет локальных правил. Для разбора нужны --live или --recorded")
    proposed = result = None
    if model or records is not None:
        data = model_data(trace, profile, complaint, files)
        try:
            proposal, result = obtain(data, records or {}, model)
            finding = from_model(trace, proposal, profile, files, missing)
            if finding:
                findings.append(finding)
                proposed = proposal
        except ValueError:
            missing.append("Ответ модели не соответствует формату диагноза")
        except ToolError as exc:
            missing.append(f"Нет ответа модели ({exc.code})")
    for finding in findings:
        finding["name"] = trace["steps"][finding["step"] - 1]["name"]
        finding["basis"] = "model" if "offset" in finding["evidence"] else "rule"
    verdict = decision(findings, range(1, len(trace["steps"]) + 1))
    if findings and verdict["root_step"] is None:
        missing.append("Проверки указывают на разные шаги")
    types = {f["category"] for f in findings}
    trial = None
    if runner:
        if files:
            trial = replay(runner, repo, trace, proposed if verdict["root_step"] else None, profile.tools)
        else:
            missing.append("Для повтора нужен код из указанной версии")
    return {**verdict, "trace_id": trace["id"], "trace_sha256": digest(trace), "complaint": complaint,
            "failure_type": types.pop() if verdict["root_step"] and len(types) == 1 else None,
            "git_sha": trace["sha"], "files": {k: v["sha256"] for k, v in files.items()},
            "findings": findings, "missing": missing, "replay": trial,
            "model_key": result["key"] if result else None, "usage": result["usage"] if result else None,
            "observation": proposal.reason if result and proposal.step == 0 else "",
            "next": proposal.next_check if result and proposal.step == 0 else ""}

