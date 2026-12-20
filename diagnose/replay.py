"""Запуск доверенной программы повтора. Из трейса берём только данные вызовов."""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from .common import sha256
from .project import digest


def check_version(runner, repo, trace):
    if "runner_sha256" in trace:
        if isinstance(runner, list) or sha256(Path(runner).read_bytes()) != trace["runner_sha256"]:
            return "Версия программы повтора отличается от версии в трейсе"
        if not repo:
            return None
    revision = trace["sha"]
    if not repo or not isinstance(revision, str) or not re.fullmatch("[0-9a-f]{40}", revision):
        return "Для повтора нужен репозиторий с версией из трейса или хеш локальной программы"
    command = ["git", "--no-replace-objects", "-C", str(repo), "cat-file", "-e", f"{revision}^{{commit}}"]
    if subprocess.run(command, capture_output=True, timeout=10, check=False).returncode:
        return "В репозитории нет версии из трейса"
    return None


def change(actions, proposal, tools):
    i = proposal.step - 1
    edited = actions.copy()
    if proposal.edit == "none":
        return None
    if proposal.edit != "insert_before" and actions[i]["name"] not in tools:
        raise ValueError("Замена этого шага не разрешена")
    if proposal.edit == "drop":
        edited.pop(i)
    elif proposal.edit == "repeat":
        edited.insert(i, actions[i])
    else:
        if proposal.tool not in tools:
            raise ValueError("Инструмент вне списка разрешённых замен")
        call = {"name": proposal.tool, "input": json.loads(proposal.argument_json)}
        if proposal.edit == "insert_before":
            edited.insert(i, call)
        else:
            edited[i] = call
    return edited if digest(edited) != digest(actions) else None


def local_command(runner, repo):
    if isinstance(runner, list):
        program, *args = runner
        command = [shutil.which(program) or program, *args]
    else:
        path = Path(runner).resolve()
        command = [sys.executable, "-I", str(path)] if path.suffix == ".py" else [str(path)]
    if repo:
        command.extend(["--repo", str(Path(repo).resolve())])
    return command


def validate_checks(checks):
    if not isinstance(checks, dict) or not checks:
        raise ValueError("В checks нужны именованные проверки")
    for name, passed in checks.items():
        if not name.strip() or type(passed) is not bool:
            raise ValueError("Для каждой проверки нужны название и логический результат")


def run(runner, repo, trace, actions, timeout=30):
    data = {"trace_id": trace["id"], "git_sha": trace["sha"], "steps": actions}
    process = subprocess.run(
        local_command(runner, repo), input=json.dumps(data, allow_nan=False), text=True, capture_output=True,
        timeout=timeout, check=True,
        env={"PATH": os.defpath, "PYTHONUTF8": "1"})
    result = json.loads(process.stdout)
    if not isinstance(result, dict) or not isinstance(result.get("steps"), list) or "final" not in result:
        raise ValueError("Неверный ответ программы повтора")
    if "checks" in result:
        validate_checks(result["checks"])
    for action, step in zip(actions, result["steps"]):
        if not isinstance(step, dict) or "output" not in step or type(step.get("error")) is not bool:
            raise ValueError("В результате вызова нет выхода или признака ошибки")
        if step["name"] != action["name"] or digest(step["input"]) != digest(action["input"]):
            raise ValueError("Программа вернула другой вызов")
    if len(result["steps"]) > len(actions):
        raise ValueError("Программа вернула лишние шаги")
    return result


def calls(trace):
    return [{"name": s["name"], "input": s["input"]} for s in trace["steps"]]


def matches(original, trace):
    return all(key in original and digest(original[key]) == digest(trace[key])
               for key in ("steps", "final", "state") if key in trace)


def unchanged_answer(before, after):
    return ("state" in before and "state" in after
            and digest(before["state"]) != digest(after["state"])
            and digest(before["final"]) == digest(after["final"]))


def change_result(original, after, edited, proposal):
    if len(after["steps"]) < len(edited):
        return {"problem": "Повтор оборвался до конца списка вызовов. Эффект не оценивали"}
    i = proposal.step - 1 + int(proposal.edit == "repeat")
    if digest(original["steps"][:i]) != digest(after["steps"][:i]):
        return {"problem": "До проверяемого шага результаты уже различались. Эффект не оценивали"}
    if original.get("checks", {}).keys() != after.get("checks", {}).keys():
        return {"problem": "До и после изменения программа вернула разные наборы проверок"}
    result = {
        "edit": proposal.edit, "step": proposal.step,
        "call": None if proposal.edit == "drop" else edited[i],
        "observed": None if proposal.edit == "drop" else after["steps"][i],
        "errors_before": sum(s["error"] for s in original["steps"]),
        "errors_after": sum(s["error"] for s in after["steps"]),
        "final_changed": digest(after["final"]) != digest(original["final"]), "after_sha256": digest(after),
    }
    if "state" in original and "state" in after:
        result.update(before_state=original["state"], after_state=after["state"])
        if not result["final_changed"]:
            result["review_final"] = unchanged_answer(original, after)
    if "checks" in after:
        result["checks_after"] = after["checks"]
    return result


def replay(runner, repo, trace, proposal, tools, timeout=30):
    actions = calls(trace)
    trial = {"baseline": "error", "edit": None}
    try:
        original = run(runner, repo, trace, actions, timeout)
        if not matches(original, trace):
            return {"baseline": "mismatch", "edit": None}
        trial = {"baseline": "matched", "edit": None}
        if "checks" in original:
            trial["checks_before"] = original["checks"]
        edited = change(actions, proposal, tools) if proposal else None
        if edited is not None:
            after = run(runner, repo, trace, edited, timeout)
            trial.update(change_result(original, after, edited, proposal))
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError, TypeError, KeyError):
        trial["problem"] = "Не удалось выполнить проверку в локальной среде"
    return trial
