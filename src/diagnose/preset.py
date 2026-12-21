"""Разбор через пресет, который умеет повторять вызов с заменой выхода шага."""

from typing import Protocol

from .engine.adapter import AgentAdapter
from .engine.diagnosis import analyze
from .project import digest, field
from .rules import ABSENT, proof


class Preset(Protocol):
    def open(self, row: dict | None, *, trace_id: str | None, complaint: str) -> tuple[str, AgentAdapter, object | None]:
        """Вернуть ID, окружение одного запуска и при наличии модель для выбора гипотез."""
        ...


def step_rows(trace, report):
    for number, (name, result) in enumerate(report["step_verdicts"].items(), 1):
        path = "/trace/spans/" + name.replace("~", "~0").replace("/", "~1")
        span = trace["spans"].get(name, {})
        verdict = result if result in ("ok", "fail") else "unchecked"
        yield {"number": number, "name": name, "verdict": verdict, "path": path if span else None,
               "error": bool(span.get("error")) or span.get("level") == "ERROR",
               "sha256": digest(span) if span else None}


def verified_values(data, result):
    values = {}
    for ref in result["citations"]:
        path = ref["pointer"]
        if not isinstance(path, str) or field(data, path, ABSENT) is ABSENT:
            raise ValueError("Не найдено доказательство для отчёта")
        value = proof(data, path)
        if value["sha256"] != ref["value_sha256"]:
            raise ValueError("Значение по ссылке не совпало с доказательством")
        values[ref["ref"]] = value
    return values


def confirmed_steps(result):
    if result["status"] != "confirmed":
        return set()
    return {result["root_step"]} | {s["step"] for s in result["secondary"] if s["necessity"] == "needed"}


def series(result):
    for trial in result["replay"]:
        names = ", ".join(trial["steps"])
        yield "Подстановка в " + names, trial["wrong_after"], trial["completed"]
        for check in trial.get("necessity_checks", []):
            yield "Без замены " + check["step"], check["wrong"], check["completed"]


def summary(result):
    if not result["replay"]:
        return []
    trial = result["replay"][0]
    rows = [("Исходный запуск", trial["wrong_before"], trial["n"]), *series(result)]
    return [{"change": text, "wrong": wrong, "total": total} for text, wrong, total in rows]


def replay_notes(result):
    missing = list(result["missing"])
    missing.extend(f"{p['tool']} ({p['error']})" for p in result["problems"])
    if not missing and result["status"] == "unresolved":
        missing.append("По доступным данным нельзя проверить итог или выбрать один шаг.")
    elif not missing and result["status"] == "probable" and result["root_step"]:
        if result["replay_count"]:
            missing.append("Повторы не подтвердили влияние шага на итог.")
        else:
            missing.append("Для контрольной подстановки не удалось получить эталон шага.")
    return missing


def analyze_preset(preset, profile, row, trace_id, complaint, analysis_id):
    key, sandbox, model = preset.open(row, trace_id=trace_id, complaint=complaint)
    if set(sandbox.description.failure_types.values()) - profile.taxonomy.keys():
        raise ValueError("В таксономии проекта нет части видов сбоев пресета")
    data = {}
    result = analyze(key, complaint, sandbox, model=model, analysis_id=analysis_id, inputs=data)
    trace = data["trace"]
    if not trace or trace["trace_id"] != key:
        raise ValueError("Для разбора нужен трейс с указанным ID")

    steps = list(step_rows(trace, result))
    by_name = {s["name"]: s for s in steps}
    if hasattr(preset, "evidence_data"):
        data.update(preset.evidence_data(key))
    citations = verified_values(data, result)
    verified = confirmed_steps(result)
    if row and "observations" in row:
        ids = {item["name"]: item.get("id") for item in row["observations"]}
        for step in steps:
            step["observation_id"] = ids.get(step["name"])
    reasons = getattr(preset, "reasons", {})
    findings = []
    for item in result["findings"]:
        step = by_name[item["step"]]
        refs = [citations[ref] for ref in item["evidence"] if ref in citations]
        if not refs and step["path"]:
            refs = [proof(data, step["path"])]
        value = refs[0] | {"related": refs[1:]} if refs else {}
        cause = ". ".join(reasons.get(r, r) for r in item["reasons"])
        findings.append({"name": step["name"], "step": step["number"], "basis": "rule",
                         "category": result["failure_types"][step["name"]], "reason": cause, "next": "",
                         "evidence": value, "status": "confirmed" if step["name"] in verified else "probable"})

    return {
        "analysis_id": result["analysis_id"], "trace_id": (row or {}).get("id", key),
        "source_trace_id": key, "trace_sha256": digest(trace),
        "project": profile.name, "profile_sha256": digest(profile.model_dump(mode="json")),
        "git_sha": trace["metadata"].get("git_sha"), "files": {}, "complaint": complaint,
        "status": result["status"], "root_step": by_name.get(result["root_step"], {}).get("number"),
        "root_name": result["root_step"], "failure_type": result["failure_type"], "secondary": result["secondary"],
        "steps": steps, "findings": findings, "missing": replay_notes(result), "contract": result,
        "series": summary(result), "replay_count": result["replay_count"],
        "replay": None, "verification": None, "model_key": None, "usage": None, "observation": "", "next": "",
    }
