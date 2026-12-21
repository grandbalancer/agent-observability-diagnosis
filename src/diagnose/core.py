"""Одинаковая проверка доказательств и выбор шага для всех проектов."""

import dataclasses
import subprocess
from pathlib import Path

from .common import ToolError, json_bytes, write_text
from .engine.outputs import verify_outputs
from .handoff import review
from .model import obtain
from .preset import confirmed_steps, consistency_note, replay_notes, summary
from .project import (
    Profile,
    digest,
    field,
    model_data,
    original_path,
    prepare_trace,
    snapshot,
    tokens,
)
from .references import references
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
        return None, "no_hypothesis"
    if not 1 <= proposal.step <= len(trace["steps"]):
        missing.append("Модель указала шаг за пределами трейса")
        return None, "invalid_step"
    if proposal.category not in profile.taxonomy:
        missing.append("В таксономии нет предложенного вида сбоя")
        return None, "unknown_category"
    if not proposal.reason.strip():
        missing.append("Модель не объяснила выбор шага")
        return None, "missing_reason"
    evidence = citation(trace, proposal)
    if not evidence:
        missing.append("Цитата модели не найдена на указанном шаге")
        return None, "invalid_quote"
    evidence["path"] = original_path(profile, evidence["path"], indices)
    if related := references(trace, profile, indices, proposal):
        evidence["related"] = related
    if proposal.file or proposal.line:
        src = files.get(proposal.file)
        if src and 0 <= proposal.line - src["start"] < len(src["lines"]):
            evidence["code"] = {"file": proposal.file, "line": proposal.line, "sha256": src["sha256"],
                                "text": src["lines"][proposal.line - src["start"]]}
        else:
            missing.append("Ссылка модели на код вне доступного фрагмента. Приводим только трейс")
    item = finding(proposal.step, proposal.category, proposal.reason, evidence, proposal.next_check, "model")
    return item, "accepted"


def model_check(data, trace, profile, files, records, model, missing, indices):
    try:
        proposal, result = obtain(data, records or {}, model)
        item, decision = from_model(trace, proposal, profile, files, missing, indices)
        if result["usage"].get("budget_exhausted"):
            missing.append("По счётчикам провайдера вызов превысил лимит. Повтор пропущен")
            decision = "budget_exhausted"
        return proposal, result, item, decision
    except ValueError:
        missing.append("Ответ модели не соответствует формату диагноза")
        return None, None, None, "invalid_response"
    except ToolError as exc:
        if exc.code == "budget_exhausted":
            missing.append("Расчётная стоимость вызова выше лимита. Запрос к модели не отправляли")
        else:
            missing.append(f"Нет ответа модели ({exc.code})")
        return None, None, None, exc.code


def step_list(row, trace, profile, indices, findings, checked):
    suspects = {f["step"] for f in findings if f["status"] != "observed"}
    confirmed = {f["step"] for f in findings if f["status"] == "confirmed"}
    observations = {f["step"] for f in findings if f["status"] == "observed"}
    steps = []
    for number, item in enumerate(trace["steps"], 1):
        path = original_path(profile, f"/steps/{number - 1}", indices)
        status = "ok" if number in checked else "unchecked"
        if number in observations:
            status = "observed"
        if number in suspects:
            status = "fail" if number in confirmed else "suspect"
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


def conclusion(findings, steps):
    candidates = [f for f in findings if f["status"] == "probable"]
    verdict = decision(candidates, range(1, len(steps) + 1))
    categories = {f["category"] for f in candidates}
    verdict["failure_type"] = next(iter(categories)) if verdict["root_step"] and len(categories) == 1 else None
    return verdict


@dataclasses.dataclass
class Analyzer:
    profile: Profile
    repo: Path | None = None
    runner: Path | list[str] | None = None
    timeout: float = 30
    records: dict | None = None
    model: object | None = None
    handoff_model: object | None = dataclasses.field(default=None, kw_only=True)
    response_file: Path | None = dataclasses.field(default=None, kw_only=True)

    def with_recording(self, directory):
        if self.handoff_model:
            raise ValueError("Для записи одного ответа отключите handoff")
        if self.model is None:
            raise ValueError("Для --save-response нужен разбор с подключённой моделью")
        path = directory / "responses.jsonl"
        if path.exists():
            raise ValueError("Здесь уже есть ответ модели. Укажите другой каталог в --out")
        return dataclasses.replace(self, response_file=path)

    def local_check(self, trace, report, edits, proposal):
        if not self.runner:
            if report["status"] == "probable":
                if report.get("facts", {}).get("replay_matched"):
                    report["missing"].append("Исходный запрос дал тот же результат, что и в трейсе. Для проверки причины нужен независимый эталон.")
                else:
                    report["missing"].append("Для подтверждения причины нужен повтор в тестовой среде.")
            return
        if trace.get("order_ambiguous"):
            return
        if self.profile.source and not report["files"]:
            report["missing"].append("Для повтора нужен код из указанной версии")
            return
        try:
            problem = check_version(self.runner, self.repo, trace)
            if problem:
                report["verification"] = {"problem": problem}
            elif any(tokens(link.target)[2] == "output" for link in edits):
                self.check_outputs(trace, report, edits)
            elif edits:
                self.check_effect(trace, report, edits)
            else:
                if report["status"] == "probable":
                    report["missing"].append("Для подтверждения нужен эталон шага и проверка итога.")
                edit = proposal if report["failure_type"] else None
                report["replay"] = replay(self.runner, self.repo, trace, edit, self.profile.tools, self.timeout)
        except (OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError):
            report["verification"] = {"problem": "Программа повтора не вернула данные для проверки"}

    def check_outputs(self, trace, report, edits):
        checks = {(int(tokens(link.target)[1]) + 1, link.category) for link in edits}
        for item in report["findings"]:
            if item["status"] != "observed" and (item["step"], item["category"]) not in checks:
                report["missing"].append("Для части подозрительных шагов нет проверки результата.")
                return
        if any(shared_target(trace, self.profile, link.target) for link in edits):
            report["missing"].append("Для одного выхода заданы разные источники.")
            return
        try:
            result = verify_outputs(self.runner, self.repo, trace, edits, self.profile, self.timeout)
        except ValueError as exc:
            report["missing"].append(str(exc))
            return
        numbers = {step["name"]: i for i, step in enumerate(trace["steps"], 1)}
        proved = {numbers[name] for name in confirmed_steps(result)}
        for item in report["findings"]:
            if item["step"] in proved and item["status"] == "probable" and item["basis"] == "rule":
                item["status"] = "confirmed"
        report["missing"].extend(replay_notes(result))
        report.update(status=result["status"], failure_type=result["failure_type"],
                      root_step=numbers.get(result["root_step"]), root_name=result["root_step"],
                      analysis_id=result["analysis_id"], contract=result, series=summary(result),
                      replay_count=result["replay_count"], secondary=result["secondary"],
                      consistency_note=consistency_note(result))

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

    def run(self, row, complaint="", inspection=None, *, failed_check=False):
        if type(failed_check) is not bool:
            raise TypeError("Для failed_check нужно логическое значение")
        profile = self.profile
        trace, indices = prepare_trace(row, profile)
        files, problem = snapshot(self.repo, trace["sha"], profile.source)
        missing = [problem] if problem else []
        checked = set()
        findings, edits = check_links(row, trace, profile, indices, missing, checked)
        findings.extend(check_calls(row, trace, profile, indices, missing, checked))
        if inspection is not None:
            findings.extend(check_adapter(inspection, profile, indices, missing))

        proposal = result = model_finding = decision = None
        use_model = self.model is not None or self.records is not None
        if trace.get("order_ambiguous"):
            missing.append("У нескольких вызовов совпадает порядок. Добавьте номер события в order_by")
            if use_model:
                decision = "ambiguous_order"
        elif use_model:
            data = model_data(trace, profile, complaint, files, failed_check=failed_check)
            proposal, result, model_finding, decision = model_check(
                data, trace, profile, files, self.records, self.model, missing, indices)
            if self.response_file and result:
                self.response_file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                write_text(self.response_file, json_bytes(result).decode() + "\n")
            if model_finding:
                if any(f["status"] == "observed" and f["step"] == proposal.step
                       and f["category"] == proposal.category for f in findings):
                    model_finding["status"] = "observed"
                findings.append(model_finding)
        elif inspection is None and not (profile.links or profile.terminal_error or profile.violations):
            missing.append("Для этого профиля нужны правила, модель или сохранённые ответы")

        report = conclusion(findings, trace["steps"])
        report.update(project=profile.name, profile_sha256=digest(profile.model_dump(mode="json")),
                      trace_id=trace["id"], trace_sha256=digest(trace), complaint=complaint, git_sha=trace["sha"],
                      files={k: v["sha256"] for k, v in files.items()}, findings=findings, missing=missing,
                      replay=None, verification=None, model_key=result["key"] if result else None,
                      usage=dict(sorted(result["usage"].items())) if result else None,
                      observation=proposal.reason if result and proposal.step == 0 else "",
                      next=proposal.next_check if result and proposal.step == 0 else "")
        if decision or failed_check:
            report["model_decision"] = {"failed_check": failed_check, "result": decision or "not_requested",
                                        "proposed_step": proposal.step if proposal else None}
        if inspection is not None:
            report.update(details=inspection.details, facts=inspection.facts)
        if decision != "budget_exhausted":
            metadata = row.get("metadata")
            if isinstance(metadata, dict) and any(tokens(link.target)[2] == "output" for link in edits):
                trace = trace | {k: metadata[k] for k in ("index_version", "config_hash") if k in metadata}
            self.local_check(trace, report, edits, proposal if model_finding else None)
        if report["root_step"] is None and any(f["status"] == "probable" for f in findings):
            missing.append("Проверки указывают на разные шаги")
        if profile.fields.get("steps") == "/observations" and not profile.order_fields:
            report["order_note"] = "Номера соответствуют порядку записей в трейсе. Порядок вызовов неизвестен."
        if not findings and not missing and not report["observation"]:
            missing.append("Нет эталона, с которым можно сверить ответ агента.")
        report["steps"] = step_list(row, trace, profile, indices, findings, checked)
        if inspection:
            notes = inspection.facts.get("step_observations", {})
            names = [s["name"] for s in report["steps"]]
            for step in report["steps"]:
                note = notes.get(step["name"])
                if note and step["verdict"] == "unchecked" and not step["error"] and names.count(step["name"]) == 1:
                    for key in ("outcome", "observation"):
                        if isinstance(note.get(key), str):
                            step[key] = note[key]
        report["missing"] = list(dict.fromkeys(missing))
        if (self.handoff_model and (not inspection or inspection.allow_review) and not trace.get("order_ambiguous")
                and decision in (None, "accepted", "no_hypothesis")):
            sources = inspection.sources if inspection else {}
            report["handoff"] = review(self.handoff_model, trace, profile, files | sources, report)
        return report


def analyze(row, profile, *, complaint="", inspection=None, failed_check=False, **options):
    return Analyzer(profile, **options).run(row, complaint, inspection, failed_check=failed_check)
