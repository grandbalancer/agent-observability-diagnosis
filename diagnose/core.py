"""Проверяем, что указанный шаг, цитата и ссылка на исходный код существуют."""

import json
import re

from kt3.runtime import ToolError

from .model import obtain
from .project import digest, field, model_data, normalize, original_path, snapshot
from .replay import replay


def decision(findings, allowed_steps):
    steps = {f["step"] for f in findings if f["status"] == "probable"}
    if len(steps) == 1 and steps.issubset(allowed_steps):
        return {"status": "probable", "root_step": steps.pop()}
    return {"status": "unresolved", "root_step": None}


def rules(trace, profile, missing):
    steps = trace["steps"]
    if profile.terminal_error and steps and steps[-1]["error"]:
        yield len(steps), profile.terminal_error, "Последний вызов вернул ошибку.", f"/steps/{len(steps)-1}/error"
    for link in profile.links:
        target = re.fullmatch(r"/steps/([0-9]+)/(input|output)(/.*)?", link.target)
        if not target:
            raise ValueError(f"Неверный путь {link.target}")
        left, right = field(trace, link.source), field(trace, link.target)
        if left is None or right is None:
            missing.append(f"Для сравнения нужны оба поля {link.source} и {link.target}")
        elif digest(left) != digest(right):
            reason = f"Значение из {link.source} изменилось в {link.target}."
            yield int(target[1]) + 1, link.category, reason, link.target


def citation(trace, proposal):
    if not 1 <= proposal.step <= len(trace["steps"]) or not proposal.quote.strip():
        return None
    step = trace["steps"][proposal.step - 1]
    for name in ("input", "output", "name"):
        value = step[name]
        if value is None:
            continue
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        position = text.find(proposal.quote)
        if position >= 0:
            return {"path": f"/steps/{proposal.step - 1}/{name}", "field": name,
                    "quote": proposal.quote, "offset": position}
    return None


def from_model(trace, proposal, profile, files, missing):
    if not proposal.step:
        return None
    evidence = citation(trace, proposal)
    if not evidence or proposal.category not in profile.taxonomy or not proposal.reason.strip():
        missing.append("Не удалось проверить шаг, цитату или тип сбоя из ответа модели")
        return None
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
    findings = []
    for step, category, reason, path in rules(trace, profile, missing):
        if category not in profile.taxonomy:
            raise ValueError(f"Неизвестный тип сбоя {category}")
        evidence = {"path": path}
        findings.append(dict(step=step, category=category, status="probable", reason=reason,
                             next="Сверить контракт шага и переданные значения.", evidence=evidence))

    proposed = result = None
    if model or records is not None:
        data = model_data(trace, profile, complaint, files)
        try:
            proposal, result = obtain(data, records or {}, model)
            finding = from_model(trace, proposal, profile, files, missing)
            if finding:
                findings.append(finding)
                proposed = proposal
        except ToolError as exc:
            missing.append(f"Нет ответа модели ({exc.code})")
    for finding in findings:
        evidence = finding["evidence"]
        evidence["path"] = original_path(profile, evidence["path"])
        raw = field(row, evidence["path"])
        evidence["sha256"] = digest(raw)
        if "offset" not in evidence:
            evidence["quote"] = json.dumps(raw, ensure_ascii=False)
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

