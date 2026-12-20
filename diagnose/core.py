"""Одинаковая проверка доказательств и выбор шага для всех проектов."""

import subprocess
from dataclasses import dataclass
from pathlib import Path

from .common import ToolError, json_bytes
from .model import obtain
from .project import (
    Profile,
    digest,
    field,
    model_data,
    original_path,
    prepare_trace,
    snapshot,
)
from .replay import check_version, replay
from .rules import check_adapter, check_calls, check_links, finding, shared_target
from .verification import verify


def decision(findings, allowed_steps):
    steps = {f["step"] for f in findings if f["status"] == "probable"}
    if len(steps) == 1 and steps.issubset(allowed_steps):
        return {"status": "probable", "root_step": steps.pop()}
    return {"status": "unresolved", "root_step": None}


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


def from_model(trace, proposal, profile, files, missing, indices):
    if not proposal.step:
        return None
    evidence = citation(trace, proposal)
    if not evidence or proposal.category not in profile.taxonomy or not proposal.reason.strip():
        missing.append("Не удалось проверить шаг, цитату или тип сбоя из ответа модели")
        return None
    evidence["path"] = original_path(profile, evidence["path"], indices)
    if proposal.file or proposal.line:
        src = files.get(proposal.file)
        if src and 0 <= proposal.line - src["start"] < len(src["lines"]):
            evidence["code"] = {"file": proposal.file, "line": proposal.line, "sha256": src["sha256"],
                                "text": src["lines"][proposal.line - src["start"]]}
        else:
            missing.append("Ссылка модели на код вне доступного фрагмента. Приводим только трейс")
    return finding(proposal.step, proposal.category, proposal.reason, evidence, proposal.next_check, "model")


def model_check(trace, profile, complaint, files, records, model, missing, indices):
    data = model_data(trace, profile, complaint, files)
    try:
        proposal, result = obtain(data, records or {}, model)
        item = from_model(trace, proposal, profile, files, missing, indices)
        return proposal, result, item
    except ValueError:
        missing.append("Ответ модели не соответствует формату диагноза")
    except ToolError as exc:
        missing.append(f"Нет ответа модели ({exc.code})")
    return None, None, None


def step_list(row, trace, profile, indices, findings, checked, verdict):
    suspects = {f["step"] for f in findings if f["status"] != "observed"}
    observations = {f["step"] for f in findings if f["status"] == "observed"}
    steps = []
    for number, item in enumerate(trace["steps"], 1):
        path = original_path(profile, f"/steps/{number - 1}", indices)
        status = "ok" if number in checked else "unchecked"
        if number in observations:
            status = "observed"
        if number in suspects:
            status = "fail" if verdict["status"] == "confirmed" else "suspect"
        step = {"number": number, "name": item["name"], "error": item["error"], "verdict": status, "path": path}
        observation_id = field(row, path + profile.call.get("id", "/id"))
        if isinstance(observation_id, str) and observation_id:
            step["observation_id"] = observation_id
        steps.append(step)
    for item in findings:
        step = steps[item["step"] - 1]
        item["name"] = step["name"]
        if "observation_id" in step:
            item["observation_id"] = step["observation_id"]
    return steps


def conclusion(findings, steps, missing):
    candidates = [f for f in findings if f["status"] == "probable"]
    verdict = decision(candidates, range(1, len(steps) + 1))
    if candidates and verdict["root_step"] is None:
        missing.append("Проверки указывают на разные шаги")
    categories = {f["category"] for f in candidates}
    verdict["failure_type"] = next(iter(categories)) if verdict["root_step"] and len(categories) == 1 else None
    return verdict


@dataclass
class Analyzer:
    profile: Profile
    repo: Path | None = None
    runner: Path | list[str] | None = None
    timeout: float = 30
    records: dict | None = None
    model: object | None = None

    def local_check(self, trace, report, edits, proposal):
        if not self.runner or trace.get("order_ambiguous"):
            return
        if self.profile.source and not report["files"]:
            report["missing"].append("Для повтора нужен код из указанной версии")
            return
        try:
            problem = check_version(self.runner, self.repo, trace)
            if problem:
                report["verification"] = {"problem": problem}
            elif edits:
                self.check_effect(trace, report, edits)
            else:
                edit = proposal if report["failure_type"] else None
                report["replay"] = replay(self.runner, self.repo, trace, edit, self.profile.tools, self.timeout)
        except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError):
            report["verification"] = {"problem": "Программа повтора не вернула данные для проверки"}

    def check_effect(self, trace, report, edits):
        rules = [f for f in report["findings"] if f["basis"] == "rule"]
        if len(edits) != 1 or len(rules) != 1 or not report["failure_type"]:
            report["verification"] = {"problem": "Есть несколько расхождений. Одно изменение не объясняет их все"}
            return
        if shared_target(trace, self.profile, edits[0].target):
            report["verification"] = {"problem": "Для одного аргумента заданы несколько источников"}
            return
        result = verify(self.runner, self.repo, trace, edits[0], self.profile, self.timeout)
        report["verification"] = result
        if result.get("confirmed"):
            report["status"] = rules[0]["status"] = "confirmed"

    def run(self, row, complaint="", inspection=None):
        profile = self.profile
        trace, indices = prepare_trace(row, profile)
        files, problem = snapshot(self.repo, trace["sha"], profile.source)
        missing = [problem] if problem else []
        checked = set()
        findings, edits = check_links(row, trace, profile, indices, missing, checked)
        findings.extend(check_calls(row, trace, profile, indices, missing, checked))
        if inspection is not None:
            findings.extend(check_adapter(inspection, profile, indices, missing))

        proposal = result = model_finding = None
        if trace.get("order_ambiguous"):
            missing.append("У нескольких вызовов совпадает порядок. Добавьте номер события в order_by")
        elif self.model is not None or self.records is not None:
            proposal, result, model_finding = model_check(trace, profile, complaint, files, self.records, self.model,
                                                         missing, indices)
            if model_finding:
                if any(f["status"] == "observed" and f["step"] == proposal.step
                       and f["category"] == proposal.category for f in findings):
                    model_finding["status"] = "observed"
                findings.append(model_finding)
        elif inspection is None and not (profile.links or profile.terminal_error or profile.violations):
            missing.append("Для этого профиля нужны правила, модель или сохранённые ответы")

        report = conclusion(findings, trace["steps"], missing)
        report.update(project=profile.name, profile_sha256=digest(profile.model_dump(mode="json")),
                      trace_id=trace["id"], trace_sha256=digest(trace), complaint=complaint, git_sha=trace["sha"],
                      files={k: v["sha256"] for k, v in files.items()}, findings=findings, missing=missing,
                      replay=None, verification=None, model_key=result["key"] if result else None,
                      usage=result["usage"] if result else None,
                      observation=proposal.reason if result and proposal.step == 0 else "",
                      next=proposal.next_check if result and proposal.step == 0 else "")
        if inspection is not None:
            report.update(details=inspection.details, facts=inspection.facts)
        self.local_check(trace, report, edits, proposal if model_finding else None)
        report["steps"] = step_list(row, trace, profile, indices, findings, checked, report)
        report["missing"] = list(dict.fromkeys(missing))
        return report


def analyze(row, profile, *, complaint="", inspection=None, **options):
    return Analyzer(profile, **options).run(row, complaint, inspection)
