"""Проверка выходов именованных шагов по связям из профиля проекта."""

import json
import os
import subprocess
from uuid import uuid4

from ..common import ToolError, json_bytes
from ..project import digest, field, tokens
from ..replay import check_version, local_command, matches, validate_checks
from ..rules import conditions, resolve
from ..verification import linked_fields, replace
from .adapter import AgentDescription, ConfirmationRule, ReplayEstimate
from .diagnosis import analyze


def output_links(trace, edits, profile):
    names = [s["name"] for s in trace["steps"]]
    if len(set(names)) != len(names) or trace.get("order_ambiguous"):
        raise ValueError("Для подстановки нужны уникальные имена и однозначный порядок шагов")
    if not 1 <= len(edits) <= 3:
        raise ValueError("За один раз можно проверить от одного до трёх выходов")
    links = {}
    for rule in sorted(edits, key=lambda r: int(tokens(r.target)[1])):
        _, position, side, *_ = tokens(rule.target)
        name = names[int(position)]
        if side != "output" or name in links or name not in profile.tools or not rule.outcome:
            raise ValueError("Для шага нужна одна разрешённая замена выхода и критерий результата")
        if any(field(trace, path) is None for path in (rule.source, rule.target, rule.outcome)):
            raise ValueError("В трейсе нет одного из значений для сравнения")
        links[name] = rule
    return links


def check_steps(trace, result, overrides, profile):
    if (not isinstance(result, dict) or not isinstance(result.get("steps"), list)
            or result.get("final") is None or "state" in trace and "state" not in result):
        raise ToolError("incomplete_trace")
    before, after = trace["steps"], result["steps"]
    if len(before) != len(after):
        raise ToolError("incomplete_trace")
    for old, new in zip(before, after):
        if (not isinstance(new, dict) or old["name"] != new.get("name") or type(new.get("error")) is not bool
                or new.get("input") is None or new.get("output") is None):
            raise ToolError("incomplete_trace")
        if new["error"] and (new["name"] in overrides or not old["error"]):
            raise ToolError("step_failed")
        for rule in profile.violations:
            if rule.step in (None, old["name"]) and conditions(old, "", rule.when) is False:
                if conditions(new, "", rule.when) is not False:
                    raise ToolError("regression")
    if overrides:
        i = next(i for i, step in enumerate(before) if step["name"] in overrides)
        if digest(before[:i]) != digest(after[:i]) or digest(before[i]["input"]) != digest(after[i]["input"]):
            raise ToolError("upstream_changed")


class OutputReplay:
    def __init__(self, runner, repo, trace, edits, profile, timeout):
        self.runner, self.repo, self.profile = runner, repo, profile
        self.timeout = min(timeout, 10)
        self.links = output_links(trace, edits, profile)
        names = tuple(self.links)
        limits = profile.confirmation
        if not limits.sufficient():
            raise ValueError("Слишком слабые пороги подтверждения")
        rule = ConfirmationRule(limits.runs, limits.high, limits.low)
        self.description = AgentDescription(
            steps=names, failure_types={name: link.category for name, link in self.links.items()},
            tools=set(names), generations=set(),
            consumers={name: names[i + 1:] for i, name in enumerate(names)},
            deterministic_rule=rule, stochastic_rule=rule)
        metadata = {"git_sha": trace["sha"]}
        metadata.update({k: trace[k] for k in ("config_hash", "index_version") if k in trace})
        self.original = trace | {"trace_id": trace["id"], "metadata": metadata,
                                 "spans": {s["name"]: s for s in trace["steps"]}}
        self.protected = {key for key, ok in linked_fields(trace, profile).items() if ok}
        self.outcomes = {}
        for rule in profile.links:
            for _, link in resolve(trace, rule, []):
                value = field(trace, link.source)
                if link.outcome and value is not None and digest(field(trace, link.outcome)) == digest(value):
                    self.outcomes[link.outcome] = digest(value)
        self.checks = None
        self.unmatched = 0
        self.results = {}

    def get_trace(self, trace_id):
        return self.original

    def check_version(self, version):
        return bool(self.repo and version == self.original["sha"]
                    and check_version(self.runner, self.repo, self.original) is None)

    def read_source(self):
        return {name: field(self.original, link.source) for name, link in self.links.items()}

    def read_index(self, version):
        return {"index_version": version} if version is not None else {}

    def missing_io(self, trace):
        missing = self.description.missing_io(trace)
        if trace["final"] is None or any(s["input"] is None or s["output"] is None for s in trace["steps"]):
            missing.append("incomplete_trace")
        return missing

    def is_deterministic(self, trace):
        limits = self.profile.confirmation
        return limits.high == limits.runs and limits.low == 0

    def estimate_replay(self):
        return ReplayEstimate(0, self.timeout)

    def replay(self, overrides):
        if overrides.keys() - self.links.keys():
            raise ToolError("invalid_arguments")
        data = dict(self.original["metadata"], trace_id=self.original["trace_id"], overrides=overrides)
        try:
            process = subprocess.run(
                local_command(self.runner, self.repo), input=json_bytes(data), capture_output=True,
                timeout=self.timeout, check=True, env={"PATH": os.defpath, "PYTHONUTF8": "1"})
            result = json.loads(process.stdout)
            check_steps(self.original, result, overrides, self.profile)
            self.validate(result, overrides)
        except subprocess.TimeoutExpired as exc:
            raise ToolError("timeout") from exc
        except (OSError, subprocess.CalledProcessError) as exc:
            raise ToolError("unavailable") from exc
        except (KeyError, TypeError, ValueError) as exc:
            raise ToolError("invalid_arguments") from exc
        row = {k: result[k] for k in ("steps", "final", "state", "checks") if k in result}
        row["metadata"] = {k: result[k] for k in ("git_sha", "config_hash", "index_version") if k in result}
        row["spans"] = {s["name"]: s for s in row["steps"]}
        row["trace_id"] = result.get("trace_id", uuid4().hex)
        return row

    def validate(self, result, overrides):
        if not overrides and not matches(result, self.original):
            self.unmatched += 1
            limits = self.profile.confirmation
            if self.checks is None or self.unmatched > limits.runs - limits.high:
                raise ToolError("baseline_mismatch")
        if "checks" in result:
            validate_checks(result["checks"])
        checks = result.get("checks", {})
        if self.checks is None:
            self.checks = checks
        if self.checks.keys() != checks.keys() or any(ok and not checks[k] for k, ok in self.checks.items()):
            raise ToolError("checks_changed")
        trace = self.original | {"steps": result["steps"]}
        current = linked_fields(trace, self.profile)
        for link in self.links.values():
            if (link.source, link.target) not in current or field(result, link.outcome) is None:
                raise ToolError("incomplete_trace")
            if digest(field(trace, link.source)) != digest(field(self.original, link.source)):
                raise ToolError("source_changed")
        if (any(not current.get(key) for key in self.protected)
                or any(digest(field(result, p)) != value for p, value in self.outcomes.items())):
            raise ToolError("regression")
        if self.is_deterministic(self.original):
            value = digest([result["steps"], result["final"], result.get("state"), checks])
            if self.results.setdefault(digest(overrides), value) != value:
                raise ToolError("unstable_replay")

    def observe(self, trace, source, index, complaint, *, advanced, code_available, reference=None):
        return {name: {"step": name, "reasons": [self.profile.taxonomy[link.category]],
                       "evidence": [link.source, link.target, link.outcome], "claims": []}
                for name, link in self.links.items() if digest(field(trace, link.target)) != digest(source[name])}

    def rules_reference(self, trace, source, complaint):
        return {"basis": "links", "outcomes": [link.outcome for link in self.links.values()]}

    def model_context(self, trace, source):
        return {}

    def accept_reference(self, trace, source, reference, proposal):
        return None, []

    def complete_reference(self, reference):
        return False

    def target(self, trace, source, complaint, reference):
        return source

    def correct(self, trace, source, target, reference):
        return all(trace.get("checks", {}).values()) and all(
            digest(field(trace, link.outcome)) == digest(target[name]) for name, link in self.links.items())

    def replacement(self, step, trace, source, target, reference):
        path = self.links[step].target
        return replace(trace["steps"], path, source[step])[int(tokens(path)[1])]["output"]

    def evidence(self, trace, source, index, code_available, complaint, findings, verdicts, failure_type):
        paths = list(dict.fromkeys(path for item in findings.values() for path in item["evidence"]))
        citations = [{"ref": p, "pointer": "/trace" + p, "value_sha256": digest(field(trace, p))} for p in paths]
        return paths, citations


def verify_outputs(runner, repo, trace, edits, profile, timeout):
    sandbox = OutputReplay(runner, repo, trace, edits, profile, timeout)
    return analyze(trace["id"], "", sandbox)
