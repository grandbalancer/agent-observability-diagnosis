"""Один локальный эксперимент после совпадения исходного запуска."""

import json
import os
import subprocess
import sys

from .project import digest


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
    return edited if edited != actions else None


def run(runner, repo, trace, actions):
    data = {"trace_id": trace["id"], "git_sha": trace["sha"], "steps": actions}
    process = subprocess.run(
        [sys.executable, "-I", str(runner.resolve()), "--repo", str(repo.resolve())],
        input=json.dumps(data), text=True, capture_output=True, timeout=30, check=True,
        env={"PATH": os.defpath, "PYTHONUTF8": "1"})
    result = json.loads(process.stdout)
    if not isinstance(result.get("steps"), list) or "final" not in result:
        raise ValueError("Неверный ответ программы повтора")
    for action, step in zip(actions, result["steps"]):
        if step["name"] != action["name"] or step["input"] != action["input"]:
            raise ValueError("Программа вернула другой вызов")
    if len(result["steps"]) > len(actions):
        raise ValueError("Программа вернула лишние шаги")
    return result


def replay(runner, repo, trace, proposal, tools):
    actions = [{"name": s["name"], "input": s["input"]} for s in trace["steps"]]
    baseline = "error"
    try:
        original = run(runner, repo, trace, actions)
        if any(digest(original[key]) != digest(trace[key]) for key in ("steps", "final")):
            return {"baseline": "mismatch", "edit": None}
        baseline = "matched"
        trial = {"baseline": baseline, "edit": None}
        edited = change(actions, proposal, tools) if proposal else None
        if edited:
            after = run(runner, repo, trace, edited)
            i = proposal.step - 1 + int(proposal.edit == "repeat")
            if len(after["steps"]) < len(edited):
                trial["problem"] = "Повтор оборвался до конца списка вызовов. Эффект не оценивали"
                return trial
            if "state" in original and "state" in after:
                trial.update(before_state=original["state"], after_state=after["state"])
            trial.update(edit=proposal.edit, step=proposal.step,
                         call=None if proposal.edit == "drop" else edited[i],
                         observed=None if proposal.edit == "drop" else after["steps"][i],
                         errors_before=sum(s["error"] for s in original["steps"]),
                         errors_after=sum(s["error"] for s in after["steps"]),
                         final_changed=after["final"] != original["final"], after_sha256=digest(after))
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError, TypeError, KeyError):
        return {"baseline": baseline, "edit": None, "problem": "Не удалось выполнить проверку в локальной среде"}
    return trial
